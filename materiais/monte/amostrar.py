"""Recorte offline de duas fontes regionais em EPSG:5016. Ver README.md."""

import sys
from pathlib import Path

import numpy as np
import rasterio
from PIL import Image
from rasterio.windows import from_bounds
from scipy.ndimage import map_coordinates

# Um bloco por metro no plano. O centro da célula (0,0) é a origem.
E, N = 321650, 3616850
R = 448
GRELHA = Path(__file__).parent / 'fonte' / 'monte.npz'


def recorte(mdt, orto):
    x, z = np.mgrid[-R:R, -R:R]
    with rasterio.open(mdt) as src:
        assert src.crs.to_epsg() == 5016 and src.res == (2, 2)
        janela = from_bounds(E - 501, N - 501, E + 501, N + 501, src.transform)
        a = src.read(1, window=janela, masked=True)
        assert not np.ma.getmaskarray(a).any()
        i, j = ~src.window_transform(janela) * (E + x, N - z)
        h = map_coordinates(a, [j - 0.5, i - 0.5], order=1)
    # JPEG do WMS em (321050,3616350,322250,3617550), três amostras por metro.
    with Image.open(orto) as im:
        assert im.size == (3600, 3600)
        rgb = np.asarray(im.convert('RGB').resize((1200, 1200), Image.Resampling.BOX))
    r, g, b = rgb[700 + z, 600 + x].transpose(2, 0, 1).astype('f')
    uso = np.zeros_like(h, dtype='u1')
    uso[(g > r + 2) & (g > b + 6)] = 1  # verde
    uso[(g > r + 1) & (g > b + 4) & (g < 80)] = 2  # copa à sombra
    uso[(r > 110) & (r > g * 1.17) & (r > b * 1.4)] = 3  # telhado provável
    uso[(r > 78) & (abs(r - g) < 8) & (abs(b - g) < 10)] = 4  # pavimento claro
    print('Altitudes no recorte', h.min(), h.max())
    np.savez_compressed(GRELHA, decimetros=np.rint(h * 10).astype('<i2'), uso=uso)


if __name__ == '__main__':
    recorte(*sys.argv[1:])
