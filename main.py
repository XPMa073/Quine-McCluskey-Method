import pandas as pd
import numpy as np

#输入格式为csv文件，将最小项以“,”连接

def main():
    num_element = 0
    element_ascii = 65
    elements = []

    data_read = pd.read_csv("data.csv",                                 #读取数据
                            encoding="utf-8",
                            header=None
                            )
    data_array = np.array(data_read)                                    #将pandas读取的数据转化为array
    data_list = data_array.tolist()[0]                                  #将数组转化为list
    max_value=max(data_list)
    num_element = max_value.bit_length()                                #确定需要多少个变量

    for i in range(num_element):
        elements.append(chr(element_ascii)) 
        element_ascii += 1

    print(data_list,"\n",max_value,"\n",num_element,"\n",elements[num_element-1])                    #测试







if __name__ == "__main__":
    main()
