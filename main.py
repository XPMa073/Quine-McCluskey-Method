import pandas as pd
import numpy as np

#输入格式为csv文件，将最小项以“,”连接
file_name = 'data.csv'

def read(datafile):                                                      #读取数据
    num_element = 0                                                      #所需变量数，初始化

    data_read = pd.read_csv(datafile,                                    #读取数据为一个list
                            encoding="utf-8",
                            header=None
                            )
    data_list = np.array(data_read)[0]

    max_value = int(max(data_list))                                     #确定需要多少个变量
    num_element = max_value.bit_length()

    data_bin = [format(x, f'0{num_element}b') for x in data_list]       #转二进制代码
    data_binstr = list(map(list,data_bin))
    data_binnum = [list(map(int, binary_list)) for binary_list in data_binstr]

    return data_binnum , num_element                                    #返回二进制二维数组、元素数量



def main():
    data , num_element=read(file_name)                                  #读取数据



    A_ascii = 65                                                        #变量ascii码，65为A
    elements = []
    for i in range(num_element):                                        #创建包含需要用到的变量名的list
        elements.append(chr(A_ascii+i)) 

    print(data)                    #测试


if __name__ == "__main__":
    main()
