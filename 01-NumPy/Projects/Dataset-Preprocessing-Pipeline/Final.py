import numpy as np

import numpy as np

data = np.array([
    [100, 3, 5, 8, 3.5],
    [120, 3, 2, 5, 4.2],
    [80, 2, 10, 15, 2.1],
    [150, 4, 1, 3, 6.5],
    [90, 2, 8, 12, 2.8],
    [110, np.nan, 4, 7, 3.8],
    [130, 3, 6, 6, 4.5],
    [200, 5, 0, 2, 9.0],
    [70, 2, 15, 20, 1.8],
    [100, 3, 5, 8, 3.5],
    [np.nan, 3, 7, 10, 3.2],
    [140, 4, 3, 4, 5.5],
    [95, 2, np.nan, 11, 3.0],
    [1000, 4, 2, 5, 8.0],
    [105, 3, 5, np.inf, 3.6],
    [115, 3, 4, 9, 4.0],
    [-50, 2, 5, 10, 2.5],
    [160, 4, 2, 4, 6.8],
    [85, 2, 12, 18, 2.3],
    [125, 3, 6, 7, 4.3],
    [135, 4, 3, 5, 5.0],
    [175, 4, 1, 3, 7.5]
])


print("------------------------- stage 1 -------------------------------")
shape =data.shape
dimension = data.ndim
size = data.size
type = data.dtype
count_inf = np.sum(np.isinf(data))
repace_row = data.shape[0]-np.unique(data,axis=0).shape[0]

data_new = np.where(np.isinf(data),np.nan,data)
mean_colum = np.nanmean(data_new,axis=0)

print(shape,dimension,size,count_inf,repace_row,type)
print(mean_colum)
print(np.sum(np.isnan(data), axis=0))

print("------------------------- stage 2 -------------------------------")

clean_data = np.unique(data_new,axis=0)
mask = (clean_data[:,0]>0) | (np.isfinite(clean_data[:,0]) == False)
clean_data = clean_data[mask]


print("row before : ",data.shape[0])
print("row after : ",clean_data.shape[0])
print(clean_data)


print("------------------------- stage 3 -------------------------------")
feature= clean_data[:,0:4]
target = clean_data[:,4]

print(feature.shape,target.shape)

print("------------------------- stage 4 -------------------------------")

#Train 70% Test 30%

rng = np.random.default_rng(42)
index = rng.permutation(clean_data.shape[0])

n = index.size
n_train =int( n * 0.7)
n_test = n-n_train
index_train = index[:n_train]
index_test = index[n_train:]

#print(index_train , index_test)

feature_train = feature[index_train]
feature_test = feature[index_test]

target_train = target[index_train]
target_test = target[index_test]

print("Shape Feature  ")
print("Feature Train : ", feature_train.shape)
print("Feature Test : ",feature_test.shape)

print("Shape Target")
print("Target Train : ",target_train.shape)
print("Target Test : ",target_test.shape)


print("------------------------- stage 5 -------------------------------")

median_feature = np.nanmedian(feature_train,axis=0)
#print(median_feature)

mask1 = np.isnan(feature_train)
mask2 = np.isnan(feature_test)

feature_train = np.where(mask1,median_feature,feature_train)
feature_test = np.where(mask2,median_feature,feature_test)

nan_count_train = np.sum(np.isnan(feature_train))
inf_count_train = np.sum(np.isinf(feature_train))

nan_count_test = np.sum(np.isnan(feature_test))
inf_count_test = np.sum(np.isinf(feature_test))

feature_nan_inf = nan_count_train+inf_count_train+nan_count_test+inf_count_test
print("feature_nan_inf :",feature_nan_inf)

print("------------------------- stage 6 -------------------------------")

#Q1 of FeatureTrain
Q1 = np.percentile(feature_train,25,axis=0)
Q3 = np.percentile(feature_train,75,axis=0)

IQR = Q3 - Q1

lower = Q1 - (1.5*IQR)
upper = Q3 + (1.5*IQR)

outlier_feature_train = (feature_train < lower) | (feature_train > upper)

count_outlier_colum = np.sum(outlier_feature_train,axis=0)
print(count_outlier_colum)

mask = np.any(outlier_feature_train,axis=1)
print(feature_train[mask])

print("------------------------- stage 7 -------------------------------")

min_feature = np.min(feature_train,axis=0)
max_feature = np.max(feature_train,axis=0)

range_ori = max_feature-min_feature
ranges = np.where(range_ori==0,1,range_ori)

normalize_feature_train = (feature_train - min_feature) / (ranges)
normalize_feature_test = (feature_test - min_feature) / (ranges)
print("Min:", min_feature)
print("Max:", max_feature)
print("Original Range:", range_ori)
print("Safe Range:", ranges)

print("feature test normalize")
print(normalize_feature_test)
final_x_train = normalize_feature_train
final_x_test = normalize_feature_test

final_y_train = target_train
final_y_test = target_test
print("------------------------- stage 8 -------------------------------")

nan_feature_train_chk = np.sum(np.isnan(feature_train))
inf_feature_test_chk = np.sum(np.isinf(feature_test))

nan_target_train_chk = np.sum(np.isnan(target_train))
inf_target_test_chk = np.sum(np.isinf(target_test))

dim_feature_train = feature_train.ndim
dim_feature_test = feature_test.ndim

dim_target_train = target_train.ndim
dim_target_test = target_test.ndim

row_feature_train = feature_train.shape[0]
target_train_size = target_train.size

row_feature_test = feature_test.shape[0]
target_test_size = target_test.size

colum_feature_train = feature_train.shape[1]
colum_feature_test = feature_test.shape[1]


# n_train  n_test  n 

print(index_train)
print(index_test)

mask_range = range_ori == 0
colum_zero = np.all(final_x_train[:, mask_range] == 0)
print(mask_range)
if(np.all(mask_range==False)):
    print("Constant Column : PASS")
else:
    if(np.all(colum_zero==True)):
        print("All Colum Is Zero")
    else:
        print("Have Colum Not Zero")
print(normalize_feature_train)
print(normalize_feature_test)
#------------------------------------------------------------------

#--------------------Final-----------------------------------------

print("========== DATASET SUMMARY ==========")

count_check = np.array([
    data.shape[0],
    clean_data.shape[0],
    data.shape[0]-clean_data.shape[0],
    feature_train.shape[0],
    feature_test.shape[0],
    feature_train.shape[1]
])

text1 = np.array([
    "Original Samples",
    "Cleaned Samples",
    "Removed Samples",
    "Training Samples",
    "Testing Samples",
    "Number of Features"
])

for i in range(len(text1)):
    print(text1[i],":",count_check[i])

print("========== FINAL VERIFICATION =======")

bool_mask = np.array([
    (np.sum(np.isnan(final_x_train)) + np.sum(np.isnan(final_x_test))+np.sum(np.isnan(final_y_train)) + np.sum(np.isnan(final_y_test)) == 0)
    ,
    np.sum(np.isinf(final_x_train)) + np.sum(np.isinf(final_x_test))
    +np.sum(np.isinf(final_y_train)) + np.sum(np.isinf(final_y_test)) == 0
    ,
    (final_x_train.ndim == 2) & (final_x_test.ndim == 2) & (final_x_train.shape[1] == 4) & (final_x_test.shape[1] == 4 ) & (final_y_train.ndim == 1) & (final_y_test.ndim == 1)
    ,
    (final_x_train.shape[0]==final_y_train.size) & (final_x_test.shape[0]==final_y_test.size)
    ,
    (final_x_train.shape[0] == n_train) & (final_y_train.shape[0] == n_train) & (final_x_test.shape[0] == n_test) & (final_y_test.shape[0] == n_test)
    ,
    np.unique(np.concatenate((index_train,index_test))).size == np.concatenate((index_train,index_test)).size
    ,
    np.all((final_x_train>=0-(10**-8)) & (final_x_train<=1+(10**-8))) & ( (np.all(mask_range==False)) | (np.all(colum_zero==True)) )
])

text2  = np.array([
    "Missing Values",
    "Infinity Values",
    "Shape Validation",
    "Sample Alignment",
    "Train/Test Split",
    "Index Overlap",
    "Normalization"
])

a = np.sum(~bool_mask)
bool_mask = np.where(bool_mask,"PASS","FALSE")

for i in range(7):
    print(text2[i],":",bool_mask[i])

if((a == 0)):
    print("=====================================\n\nFINAL STATUS: READY FOR MACHINE LEARNING")
else:
    print("=====================================\n\nFINAL STATUS: DATASET VALIDATION FAILED")