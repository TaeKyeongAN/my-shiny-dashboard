import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from palmerpenguins import load_penguins
df = load_penguins()
df["bill_length_mm"].hist(grid=False)
plt.xlabel("bill_length_mm")
plt.ylabel("count")