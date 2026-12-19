"""Faz o recorte altimétrico do MDT regional. Requer o GeoTIFF e a ortofoto WMS."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
import rasterio
from rasterio.windows import from_bounds
from scipy.ndimage import map_coordinates

CENTRO = (288126, 3632924)  # EPSG:5016, centro da lanterna na ortofoto de 2023
RAIO = 384


def coordenadas():
    x, z = np.mgrid[-RAIO:RAIO, -RAIO:RAIO]
    r = np.hypot(x, z)
    # Reservar a planta do edifício. A transição começa antes na frente de mar.
    protegido = 1/np.maximum(1e-10,np.maximum(np.maximum(-x/11,x/36),np.maximum(-z/38,z/21)))
    t = np.maximum(0, r*(1-protegido))
    k = 1 + 4*(t-4*(1-np.exp(-t/4)))/np.maximum(1, r)
    a = np.radians(13.4)
    return (CENTRO[0]+k*(x*np.cos(a)-z*np.sin(a)),
            CENTRO[1]-k*(x*np.sin(a)+z*np.cos(a)))


def ler(tif, orto):
    e, n = coordenadas()
    E, N = CENTRO
    with rasterio.open(tif) as src:
        assert src.crs.to_epsg() == 5016 and src.res == (2, 2)
        janela = from_bounds(E-2900, N-2900, E+2900, N+2900, src.transform)
        elev = src.read(1, window=janela, boundless=True, masked=True)
        i, j = ~src.window_transform(janela) * (e, n)
        validos = np.ma.masked_less(elev, -5)
        h = map_coordinates(validos.filled(0), [j-.5, i-.5], order=1)
        mar = map_coordinates(np.ma.getmaskarray(validos).astype('u1'), [j-.5, i-.5], order=0)
        h[mar == 1] = -1
    # Usamos só classes de solo. As fotografias não são texturas do jogo.
    rgb = np.asarray(Image.open(orto).convert('RGB')).astype('f')
    assert rgb.shape == (2400, 2400, 3)
    r,g,b = [map_coordinates(t, [(N-n)/2+1199.5, (e-E)/2+1199.5], order=1)
             for t in rgb.transpose(2, 0, 1)]
    usos = np.zeros_like(mar)
    usos[(r>g+6) & (r>90)] = 1  # terra seca
    usos[(g>r+4) & (g>b+9)] = 2  # vegetação
    usos[(g>r+1) & (g>b+6) & (g<90) & (g>42)] = 3  # copa escura
    usos[(r>145) & (r>g*1.25) & (r>b*1.45)] = 4  # telhado provável
    usos[(h<40) | (np.hypot(e-E,n-N)<40)] = 0
    return np.rint(h*10).astype('<i2'), usos


if __name__ == '__main__':
    h, usos = ler(*sys.argv[1:])
    print('Cotas (m)', h.min()/10, h[RAIO,RAIO]/10, h.max()/10)
    np.savez_compressed(Path(__file__).parent/'fonte'/'cabo.npz', decimetros=h, uso=usos)
