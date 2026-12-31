# The antenna data

`uav_patch_bottom.csv.gz` is the simulated far field of a 28 GHz patch antenna, mounted under a
DJI Matrice 100 drone. Vasilii Semkin (VTT) made it for this paper. Credit both if you use it:

> W. Xia, M. Polese, M. Mezzavilla, G. Loianno, S. Rangan and M. Zorzi, "Millimeter Wave Remote
> UAV Control and Communications for Public Safety Scenarios," *IEEE SECON*, 2019.
> [doi:10.1109/SAHCN.2019.8824919](https://doi.org/10.1109/SAHCN.2019.8824919)

| Column | Meaning |
|---|---|
| `Elevation` | -90 to 90 degrees, in steps of 2. **+90 is straight down**: -90 is θ = 0, and +90 is θ = 180° |
| `Azimuth` | φ, from 0 to 360 degrees, in steps of 2. 360 repeats 0 |
| `Frequency` | 28 GHz in every row |
| `TotVReal`, `TotVImag` | The θ part of the field, up to one scale factor |
| `TotHReal`, `TotHImag` | The φ part of the field, with the same factor |
| `Var9` | Empty |

The file is compressed. NumPy and pandas open it as it is, with no need to unpack it.

The azimuth changes fastest, so the rows fill a table of 91 elevations by 181 azimuths.
Without the repeated azimuth of 360, it is 91 by 180. `read()` in `antenna.py` does this for you.
