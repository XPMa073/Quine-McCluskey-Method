import pandas as pd
import numpy as np
import copy

#输入格式为csv文件，将最小项以“,”连接
file_name = 'data.csv'
num_element = 0
def read(datafile):                                                         #读取数据
    global num_element                                                      #所需变量数，初始化

    data_read = pd.read_csv(datafile,                                       #读取数据为一个list
                            encoding="utf-8",
                            header=None
                            )
    data_list = np.array(data_read)[0]

    max_value = int(max(data_list))                                         #确定需要多少个变量
    num_element = max_value.bit_length()

    data_bin = [format(x, f'0{num_element}b') for x in data_list]           #转二进制代码
    data_binstr = list(map(list,data_bin))
    data_binnum = [list(map(int, binary_list)) for binary_list in data_binstr]
    data_binnum_hash = [tuple(x) for x in data_binnum]
    data_list = [set([int(x)]) for x in data_list]
    data_dict = dict(zip(data_binnum_hash, data_list))
    # return data_binnum                                                    #返回二进制二维数组
    return data_dict                                                        #返回字典，二进制代码对应最小项

def simplify(input_dict):                                                   #进行一次合并
    input = [list(_) for _ in input_dict.keys()]                            #根据字典的键提取代码
    operate = 0                                                             #记录合并次数
    list_dict = {}                                                          #创建num_element+1个列表，根据最小项二进制代码分组
    delete = set([])
    for i in range(num_element + 1):
        list_name = 'list_value_' + str(i)
        list_dict[list_name] = []
    for i in range(len(input)):
        list_name = 'list_value_' + str(input[i].count(1))
        list_dict[list_name].append(i)

    for i in range(num_element):                                            #创建合并后的项,2代表“-”
        list_x_name = 'list_value_' + str(i)
        list_y_name = 'list_value_' + str(i + 1)
        for x in list_dict[list_x_name]:
            for y in list_dict[list_y_name]:
                change = 0
                diff_order = -1
                for j in range(num_element):
                    if input[x][j] != input[y][j]:
                        diff_order = j
                        change += abs(input[x][j]-input[y][j])
                if change == 1:
                    operate += 1
                    diff = copy.deepcopy(input[x])
                    diff[diff_order] = 2
                    if tuple(diff) not in input_dict:
                        input_dict[tuple(diff)] = set()
                    input_dict[tuple(diff)].update(input_dict[tuple(input[x])],input_dict[tuple(input[y])])
                    delete.add(tuple(input[x]))
                    delete.add(tuple(input[y]))
    for x in delete:
        del input_dict[x]
    return input_dict, operate

def check(dict):
    buffer = output = set([])                                               #初始化输出与“缓存器”
    for key, value_set in dict.items():                                     #检查是否包含唯一最小项
        for element in value_set:
            counter = 0
            for value_set_2 in dict.values():
                if element in value_set_2:
                    counter += 1
            if counter == 1:
                buffer.add(key)
                break
    output.update(buffer)                                                   #将缓存器内容推到输出
    
    left_dict = copy.deepcopy(dict)                                         #挑出剩下的
    while len(list(left_dict.keys())):
        left_dict, buffer = left_function(left_dict, buffer)
        output.update(buffer)

    return list(output)

def left_function(dict, buffer):
    left = copy.deepcopy(dict)                                              #挑出剩下的
    delete = set([])
    for key in left.keys():
        if key in buffer:
            delete.add(key)
            continue
        for key_2 in buffer:
            for element in left[key_2]:
                if element in dict[key_2]:
                    left[key].discard(element)
    for key in delete:
        del left[key]
    
    delete = set([])                                                        #去除子集
    same = set([])
    for i in range(len(list(left.keys())) - 1):
        for j in range(i + 1, len(list(left.keys()))):
            if left[list(left.keys())[i]].issubset(left[list(left.keys())[j]]):
                delete.add(list(left.keys())[i])
            elif left[list(left.keys())[j]].issubset(left[list(left.keys())[i]]) and list(left.keys())[i] != list(left.keys())[j]:
                delete.add(list(left.keys())[j])
    for key in delete:
        del left[key]

    if len(list(left.keys())):
        buffer = {list(left.keys())[0]}

    return left, buffer

def output(result):                                                        #输出函数
    for i in range(len(result)):
        for j in range(num_element):
            match result[i][j]:
                case 0:
                    print(f"{chr(65+j)}'",end='')
                case 1:
                    print(chr(65+j),end='')
                case 2:
                    print(end='')
                case _:
                    print('error')
        if i != (len(result)-1):
            print('+',end='')
    return 0

def main():
    data_dict = read(file_name)                                             #读取数据

    while 1 :                                                               #进行迭代合并
        data_dict, operate = simplify(data_dict)
        if operate == 0:
            break

    result = check(data_dict)                                               #最终输出结果（为一个嵌套列表，以包含多个解）

    output(result)


if __name__ == "__main__":
    main()
