from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

area=[[200], [400], [600], [800], [1000]]
price=[3000000,6000000,8000000,10000000,12000000]

area_train,area_test,price_train,price_test=train_test_split(area,price,test_size=0.2)
# print("AREA_train:",area_train)
# print("AREA_test:",area_test)
# print("PRICE_train:",price_train)
# print("PRICE_test:",price_test)

model=LinearRegression()
model.fit(area_train,price_train)

pred=model.predict([[500]])
print(pred)

mse=mean_squared_error(price_test,pred)
print(mse)
per=f"{mse*100}%"
print("Mean Squared Error:", per)


