#! /Library/Frameworks/Python.framework/Versions/3.11/bin/python3

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import pygwalker as pyg
sns.set_style('whitegrid')

data = pd.read_csv('data-task3-with-profile.csv')
#print(data)
data['timestamp'] = pd.to_datetime(data['timestamp'])
data['end_date'] = pd.to_datetime(data['end_date'])
data['start_date'] = pd.to_datetime(data['start_date'])
data['arrival_date'] = pd.to_datetime(data['arrival_date'])

# walker = pyg.walk(data)

# # Draw all data
# plt.figure(figsize=(18, 7))
# sns.lineplot(data=data, x="timestamp", y='heart_rate', hue='device_id' ,units='device_id' )

# # Draw the affected device
# plt.figure(figsize=(18, 7))
# devices = ["MeBiFa709"]
# newdata=data[data["device_id"].isin(devices)]
# #newdata=newdata[(newdata.timestamp.between('2023-02-16 22:00:00', '2023-02-19 06:00:00'))]
# sns.lineplot(data=newdata, x="timestamp", y='oxygen_saturation', hue='device_id' ,units='device_id' )

# # Draw sum of the oxygen
# figure, axes = plt.subplots(2, 1, sharex=True, figsize=(16,8))
# # plt.figure(figsize=(18, 7))
# plt.xticks(rotation=90)
# sns.lineplot(ax=axes[0] ,data=data, x="device_id", y='sum_oxygen_saturation')
# sns.lineplot(ax=axes[1] ,data=data, x="device_id", y='duration')

# # Draw Arrival dates
# plt.figure(figsize=(18, 7))
# plt.xticks(rotation=90)
# sns.lineplot(data=data, x="device_id", y='start_date' )

# # Draw end dates
# plt.figure(figsize=(18, 7))
# plt.xticks(rotation=90)
# sns.scatterplot(data=data, x="device_id", y='end_date' )

# # Draw start and end dates together
# plt.figure(figsize=(18, 7))
# sns.scatterplot(data=data, x="arrival_date", y="end_date", hue='device_id' )

# # Draw Vitals of recent arrival device 
# plt.figure(figsize=(18, 7))
# recent_device = ["MeBi R726"]
# recent_arrival_data=data[data["device_id"].isin(recent_device)]
# sns.lineplot(data=recent_arrival_data, x="timestamp", y='oxygen_saturation', hue='device_id' ,units='device_id' )

# # Draw both affected and recent devices
# plt.figure(figsize=(18, 7))
# recent_device = ["MeBi R726","MeBiFa709"]
# recent_arrival_data=data[data["device_id"].isin(recent_device)]
# sns.lineplot(data=recent_arrival_data, x="timestamp", y='heart_rate', hue='device_id' ,units='device_id' )

# # Draw both affected and recent devices
# plt.figure(figsize=(18, 7))
# recent_device = ["MeBi R726","MeBi R726i"]
# recent_arrival_data=data[data["device_id"].isin(recent_device)]
# sns.lineplot(data=recent_arrival_data, x="timestamp", y='heart_rate', hue='device_id' ,units='device_id' )


# Draw table of data of missing devices
plt.figure(figsize=(18, 7))
plt.axis('off') 
missed_devices = ['MeBiMe704', 'MeBiMe710','MeBi R726', 'MeBi R729', 'MeBi R712', 'MeMe B667', 'MeBiFa709', 'MeMe B673', 'MeBiMe708', 'MeBi R724']
custom_data=data[data["device_id"].isin(missed_devices)]
columns_to_drop = ['heart_rate','respiratory_rate','oxygen_saturation','body_temp','timestamp','max_body_temp','age','max_respiratory_rate','sum_oxygen_saturation','max_heart_rate','min_body_temp','min_respiratory_rate']
custom_data = custom_data.drop(columns=columns_to_drop)
custom_data = custom_data.drop_duplicates()
custom_data = custom_data.sort_values('arrival_date')
table = plt.table(cellText=custom_data.values,
                  rowLabels=custom_data.index,
                  colLabels=custom_data.columns,
                  loc='center')
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1.2, 1.2)
# print (custom_data)
plt.show()

