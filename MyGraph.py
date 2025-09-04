import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 20, 100)
plt.plot(x, np.sin(x))
plt.show()

print("I am making an update!")
#py -3 -m venv myvenv # create a virtual environment
#myvenv\Scripts\activate # activate the virtual environment
#pip install matplotlib numpy # install packages in the virtual environment
