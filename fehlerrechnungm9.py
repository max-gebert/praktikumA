import uncertainties as unc
import numpy as np
import math
from uncertainties import ufloat
from uncertainties import umath
from numpy import pi
from uncertainties.umath import sqrt
g = 9.81
d1 = 805
d2 = 790
d3 = 1110

m1 = ufloat(11.0941*10**-3, 0.001*10**-3)
m2 = ufloat(11.0226*10**-3, 0.001*10**-3)
print (m := m1 - m2)
print ("+++")

hw = ufloat(8.67*10**-2,0.05*10**-2)

r = sqrt(m/(pi*hw*1000))

hk = ufloat(51.61*10**-2, 0.002*10**-2)
hg = ufloat(52.7*10**-2, 0.002*10**-2)
h = hg - hk

sigma = 1/2 * d1 * r * g * h

hl = ufloat(3.5*10**-2, 0.05*10**-2)
hr = ufloat(4.4*10**-2, 0.05*10**-2)
hu = hr - hl

sigma2 = 1/2 * r * g * (1000*hu-d1*h)
