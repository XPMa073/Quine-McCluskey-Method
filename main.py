import pandas as pd
import numpy as np

#输入格式为csv文件，将最小项以“,”连接

def main():
    num_element = 0                                                     #初始化参数
    element_ascii = 65
    elements = []

    data_read = pd.read_csv("data.csv",                                 #读取数据为一个list
                            encoding="utf-8",
                            header=None
                            )
    data_list = np.array(data_read)[0]

    max_value = int(max(data_list))                                     #确定需要多少个变量
    num_element = max_value.bit_length()

    for i in range(num_element):                                        #创建包含需要用到的变量名的list，方便输出
        elements.append(chr(element_ascii)) 
        element_ascii += 1

    data_bin = [format(x, f'0{num_element}b') for x in data_list]       #转二进制代码
    data_binstr = list(map(list,data_bin))







    print(data_binstr)                    #测试







if __name__ == "__main__":
    main()
