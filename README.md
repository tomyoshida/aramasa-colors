# aramasa-colors

The more [Aramasa](http://www.aramasa.jp/collection/colors.html) you drink, the cooler your figures become.

## Download and install

### From GitHub

```bash
pip install git+https://github.com/tomyoshida/aramasa-colors.git
```

## Available colors
```python
('lapislazuli', 'tangerine', 'viridian', 'cosmos', 'ash', 'earth',  'ecru')
```

![Available colors](aramasa.png)

## Usage

```python
import aramasa_colors

# directly specify a color name
plt.plot( ..., color='cosmos' )

# change the color list for a single figure by
plt.gca().set_prop_cycle(color=plt.get_cmap('aramasa').colors)

# change the default color list by
from cycler import cycler
plt.rcParams["axes.prop_cycle"] = cycler(color=plt.get_cmap('aramasa').colors)

# recover the default color list by
plt.rcParams["axes.prop_cycle"] = cycler(color=plt.get_cmap('tab10').colors)
```

## Example
![Example](plot.png)