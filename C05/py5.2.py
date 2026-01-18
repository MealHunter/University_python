#会员顾客的类定义
class vipcust(object):
    def buy_some(self,prod_name,price):
        disct_price=self.__dict(prod_name,price)
        self.prod_dict[prod_name]=disct_price
    def __disct(self,prod_name,price):
        if prod_name=="苹果":
            return price*0.9
        elif prod_name=="桃子":
            return price*0.8
        elif prod_name=="香蕉":
            return price*0.7
        else:
            return price