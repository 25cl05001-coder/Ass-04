# -*- coding: utf-8 -*-
"""
Created on Sun Feb  8 19:16:21 2026

@author: afiya
"""

import xarray as xr
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as cc
import cartopy.feature as cf
path = r"C:\25cl05001\mvl_lab\RFone_imd_rf_1x1_2022.nc"
data = xr.open_dataset(path)
print(data)

lat = data['LATITUDE']
lon = data['LONGITUDE']
time = data['TIME']
rf = data['RAINFALL']

rf_mean = rf.mean(dim='TIME')
rf_mean=rf_mean.plot.contourf(cmap = 'Blues',  extend = 'both',levels = 100)
plt.title('Mean rainfall map (2022)',fontsize = 18)
plt.xlabel("longitude",fontsize = 12)
plt.ylabel("latitude",fontsize = 12)


"""Q2"""
rf_djf = rf.where(rf['TIME'].dt.month.isin([12,1,2]),drop = 'True').mean(dim='TIME')
rf_MAM = rf.where(rf['TIME'].dt.month.isin([3,4,5]),drop = 'True').mean(dim='TIME')
rf_jjas = rf.where(rf['TIME'].dt.month.isin([6,7,8,9]),drop = 'True').mean(dim='TIME')
rf_ON = rf.where(rf['TIME'].dt.month.isin([10,11]),drop = 'True').mean(dim='TIME')


plt.figure(figsize =(12,10))
plt.title('seasonal mean rainfall(2022)')
plt.subplot(2,2,1)
rf_djf1=rf_djf.plot.contourf(cmap = 'Blues', extend = 'both',levels = 100)
plt.title('DJF')

plt.subplot(2,2,2)
rf_MAM1=rf_MAM.plot.contourf(cmap = 'Blues', extend = 'both',levels = 100)
plt.title('MAM')

plt.subplot(2,2,3)
rf_jjas1=rf_jjas.plot.contourf(cmap = 'Blues', extend = 'both',levels = 100)
plt.title('JJAS')

plt.subplot(2,2,4)
rf_ON1 = rf_ON.plot.contourf(cmap = 'Blues',extend = 'both',levels = 100)
plt.title('ON')

"""Q3"""


JJAS = rf.sel(TIME=slice("2022-06-01", "2022-09-30"))
CI = JJAS.sel(LONGITUDE= slice(70,90), LATITUDE= slice(18,26))
CI_mean = CI.mean(dim = ('LATITUDE','LONGITUDE'))
plt.figure(figsize =(12,5))
CI_mean.plot()
plt.title('jjas rainfall time series over central india (2022)',fontsize = 18)
plt.xlabel("Time",fontsize = 12)
plt.ylabel("Rainfall",fontsize = 12)
plt.grid(True)


"""Q4"""

CI_mean_rain = CI_mean.mean()
anomaly = CI_mean-CI_mean_rain

plt.figure(figsize =(12,5))
plt.legend(loc = 'upper right')
CI_mean.plot(label='Rainfall')
anomaly.plot(label = 'Anomaly')

plt.title('jjas rainfall and rainfall anomaly over central india (2022)',fontsize = 18)
plt.xlabel("Time",fontsize = 12)
plt.ylabel("Rainfall",fontsize = 12)
plt.grid(True)