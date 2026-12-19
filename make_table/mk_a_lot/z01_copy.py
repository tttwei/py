import json
import time
from datetime import datetime, timedelta
from decimal import Decimal

import requests
import pandas as pd


from application import request_header

pd.set_option('display.max_rows', None)        # 显示所有行
pd.set_option('display.max_columns', None)     # 显示所有列
pd.set_option('display.width', None)           # 不按终端宽度折行
pd.set_option('display.max_colwidth', None)    # 单元格内容不截断

my_json = request_header.taobao_header
my_json2 = request_header.taobao_dongding_header

today = datetime.now()
# 计算前一天日期
yesterday = today - timedelta(days=1)
# 格式化为字符串
# yesterday_str = "2026-12-12"
yesterday_str = yesterday.strftime("%Y-%m-%d")
print("前一天日期：", yesterday_str)
print("前一天日期：", type(yesterday_str))

# day_ago8 = today - timedelta(days=8)
# day_ago8_str = day_ago8.strftime("%Y%m%d")


# 淘宝群
# taobaoqun_url = (f'https://h5api.m.taobao.com/h5/mtop.taobao.chatting.seller.data.table/1.0/?jsv=2.6.2&appKey=12574478&t=1796624840202&'
#                  f'sign=7819a2cfe893dfd12ab5ebd546f7eec4&api=mtop.taobao.chatting.seller.data.table'
#                  f'&v=1.0&type=jsonp&dataType=jsonp&timeout=20000&jsonpIncPrefix=mtopjsonp1group&callback=mtopjsonpmtopjsonp1group7&'
#                  f'data=%7B%22searchType%22%3A%22SELLER%22%2C%22groupType%22%3A%22all%22%2C%22startDateInclude%22%3A%22{day_ago8_str}%22%2C%'
#                  f'22endDateInclude%22%3A%22{yesterday.strftime("%Y%m%d")}%22%7D')


# time.sleep(2)
# 私域好友
def native_friend(data_1,data_2,data_3,d):


    data1 = data_1.json()
    print('累计客户数',data1['data']['totalCustomer']['value'])
    print('累计退订数',data1['data']['totalUnsubscribeCustomer']['value'])
    print('新增退订客户数',data1['data']['addUnsubscribeCustomer']['value'])

    # 店铺会员

    data2 = data_2.json()
    # print(data2)
    print('增加会员',data2['content']['data']['newMember']['value'])
    print('会员总数',data2['content']['data']['memberCount']['value'])



    # 粉丝数
    data3 = data_3.json()
    print('新增粉丝数',data3['content']['data']['addFansCnt']['value'])
    print('粉丝总数',data3['content']['data']['totalFansCnt']['value'])

    # 淘宝群
    # data4_text = response4.text
    # 去掉开头到第一个 "(" 之前，和最后一个 ")"
    # json_str = data4_text[data4_text.index("(") + 1: data4_text.rindex(")")]
    # data4_json = json.loads(json_str)
    #
    # print(data4_json)
    # # print(data['data'])
    # print('成员总关系数',data4_json['data']['value']['data'][-1]['pv'])
    # print('新增成员数',data4_json['data']['value']['data'][-1]['new_user_uv'])
    #
    # data4_new_user_uv = data4_json['data']['value']['data'][-1]['new_user_uv']
    # 
    # if data4_new_user_uv == '-':
    #     data4_new_user_uv = 0
    # print(data4_new_user_uv)

    my_dict1={
        '日期':d,
        '手动邀请人数': 0,
        '手动增加人数': 0,
        '总增量人数':0,
        '新增退订数量':data1['data']['addUnsubscribeCustomer']['value'],
        '累计退订数量':data1['data']['totalUnsubscribeCustomer']['value'],
        '累计增量专属客服':data1['data']['totalCustomer']['value'],
        '手动邀请':0,
        '每日增量':data2['content']['data']['newMember']['value'],
        '累计增量会员':data2['content']['data']['memberCount']['value'],
        '新增人数':'-',
        '累计汇总':'-',
        '新增粉丝':data3['content']['data']['addFansCnt']['value'],
        '粉丝汇总':data3['content']['data']['totalFansCnt']['value'],
    }
    df =  pd.DataFrame(my_dict1,index=[0])
    return df
    # df.to_excel('./output/d1_私人好友.xlsx')

# 千庭店铺数据
# print('网络状态码',response4.status_code)

def mk_native_friend(day_list=None):
    if day_list is None:
        day_list = [yesterday_str]

    rows = []
    for d in day_list:
        print('for，时间：', d)

        a01_url = (
            f'https://sycm.taobao.com/qos/customerRelationship/overView.json?dateType=day&dateRange={d}%7C{d}&'
            f'_=1794924854630&token=fdb4a1cd7')
        a02_url = (
            f'https://sycm.taobao.com/xsite/flagShip/member/overview.json?dateType=day&dateRange={d}%7C{d}&'
            f'_=1794924854630&token=fdb4a1cd7')
        a03_url = (
            f'https://sycm.taobao.com/xsite/content/fans/overview.json?dateType=day&dateRange={d}%7C{d}&'
            f'_=1794924854630&token=fdb4a1cd7')

        # 专属客服
        response1 = requests.get(url=a01_url, headers=my_json)
        print('网络状态码1', response1.status_code)
        time.sleep(1.5)

        # 店铺会员
        response2 = requests.get(url=a02_url, headers=my_json)
        print('网络状态码2', response2.status_code)
        time.sleep(1.5)

        #
        response3 = requests.get(url=a03_url, headers=my_json)
        print('网络状态码3', response3.status_code)
        time.sleep(2)

        df = native_friend(response1, response2, response3, d)
        rows.append(df)
    result = pd.concat(rows, ignore_index=True)  # 拼接所有 DataFrame
    print(result)
    result.to_excel(f'./test004.xlsx')


def self_shop(data_1,data_2,day):
    # f = open('a.json', 'r', encoding='utf-8')
    #
    # data4 = json.load(f)
    #
    # f.close()
    data4 = data_1

    # data4 = response4.json()
    data4_list = data4['data']['data']
    # 手淘搜索	手淘推荐	店铺超链	手淘淘宝直播	我的淘宝	购物车	直通车	引力魔方	万相台
    my_dict = {
                '日期': day,
                '手淘搜索': 0,
               '手淘推荐': 0,
               '店铺超链': 0,
               '淘宝直播': 0,
               '我的淘宝': 0,
               '购物车': 0,
               '关键词推广': 0,  # 直通车
               '人群推广': 0,  # 引力魔方
               '智能场景': 0,  # 万相台
               '汇总1':0,
               '日期1': day,
               '手淘搜索（金额）': 0,
               '手淘推荐（金额）': 0,
               '店铺超链（金额）': 0,
               '淘宝直播（金额）': 0,
               '我的淘宝（金额）': 0,
               '购物车（金额）': 0,
               '关键词推广（金额）': 0,
               '人群推广（金额）': 0,
               '智能场景（金额）': 0,
               '汇总2':0,}
    for i in data4_list:



        if i['pageName']['value'] in my_dict.keys():
            # print(j['pageName']['value'])
            # my_dict[i] = j['uv']['value']
            my_dict[i['pageName']['value']] = i['uv']['value']

            # n2 = i+'（金额）'
            # print(n2)
            pay_amt2 = str(i['payAmt']['value'])

            my_dict[i['pageName']['value'] + '（金额）'] = Decimal(pay_amt2).quantize(Decimal("0.00"))


    my_dict['汇总1'] = data_2['data']['uv']
    pay_amt = str(data_2['data']['payAmt'])
    if '.' in pay_amt:
        a_0 = pay_amt.split('.')[0]
        a_1 = pay_amt.split('.')[1]
        my_dict['汇总2'] = a_0 + '.' +a_1[0:2]
    else:
        my_dict['汇总2']=pay_amt

    df1 = pd.DataFrame(my_dict, index=[0])
    print(str(df1))
    return df1
    # df1.to_excel(f'./output/d2_{file_name}.xlsx')

# 1万 ~ 2.5万
def nowan(s1,s2):
    str1 = s1.strip()
    # print(str1)
    str2 = s2.strip()
    # print(str2)
    if '万' in str1:
        str1 = str1[:-1]
        str1 = float(str1) * 10000
    # print('str1:',str1)

    if '万' in str2:
        str2 = str2[:-1]
        str2 = float(str2) * 10000
    # print('str2',str2)

    ave = (int(str1) + int(str2))/2
    return int(ave)


# 其他店铺（单一店铺）
def other_shop(data_1,data_2,day):
    # f2 = open('test2.json', 'r', encoding='utf-8')

    # data5 = json.load(f2)
    data5 = data_1

    # f2.close()

    # data5 = response5.json()

    my_dict2 = {
                '日期': day,
                '手淘搜索': 0,
                '手淘推荐': 0,
                '店铺超链': 0,
                '淘宝直播': 0,
                '我的淘宝': 0,
                '购物车': 0,
                '关键词推广': 0,  # 直通车
                '人群推广': 0,  # 引力魔方
                '智能场景': 0,  # 万相台
                '汇总1':0,
                '日期1': day,
                '手淘搜索（人数）': 0,
                '手淘推荐（人数）': 0,
                '店铺超链（人数）': 0,
                '淘宝直播（人数）': 0,
                '我的淘宝（人数）': 0,
                '购物车（人数）': 0,
                '关键词推广（人数）': 0,
                '人群推广（人数）': 0,
                '智能场景（人数）': 0,
                '汇总2':0,}


    def find_by_key(k, mylist):
        my_dict2_key_list = ['手淘搜索', '手淘推荐', '店铺超链', '淘宝直播', '我的淘宝', '购物车', '关键词推广',
                             '人群推广', '智能场景']

        for i1 in mylist:


            # 逻辑

            if i1['pageName']['value'] in my_dict2_key_list:
                if '~' in i1['rivalShop1Uv']['value']:
                    str_arr = i1['rivalShop1Uv']['value'].split('~')
                    my_dict2[i1['pageName']['value']] = nowan(str_arr[0],str_arr[1])
                else:
                    my_dict2[i1['pageName']['value']] = i1['rivalShop1Uv']['value']

                if '~' in i1['rivalShop1PayByrCnt']['value']:
                    str_arr = i1['rivalShop1PayByrCnt']['value'].split('~')

                    my_dict2[i1['pageName']['value'] + '（人数）'] = nowan(str_arr[0],str_arr[1])
                else:
                    my_dict2[i1['pageName']['value'] + '（人数）'] = i1['rivalShop1PayByrCnt']['value']

            if k in i1:
                find_by_key(k, i1[k])

    find_by_key('children', data5['data']['data'])



    # 访客数
    if '~' in data_2['data']['rivalShop1']['uv']['value']:
        str_arr1 = data_2['data']['rivalShop1']['uv']['value'].split('~')

        my_dict2['汇总1'] =  nowan(str_arr1[0],str_arr1[1])
    else:
        my_dict2['汇总1'] = data_2['data']['rivalShop1']['uv']['value']

    # 金额数

    if '~' in data_2['data']['rivalShop1']['payByrCnt']['value']:
        str_arr2 = data_2['data']['rivalShop1']['payByrCnt']['value'].split('~')


        my_dict2['汇总2'] =  nowan(str_arr2[0],str_arr2[1])
    else:
        my_dict2['汇总2'] = data_2['data']['rivalShop1']['payByrCnt']['value']

    df2 = pd.DataFrame(my_dict2, index=[0])
    print(str(df2))
    return df2
    # df2.to_excel(f'./output/d2_{file_name}.xlsx')

def mk_other_shop(day_list=None):
    if day_list is None:
        day_list = [yesterday_str]


    rival_user_id_list = {
        'RAzN8HWXx11C4gk4uRZiepAAAVGERf5gURWbjqWiiEd5Rweyged': '宋凰',
        'RAzN8HWMghydq7ZcKRgWJpyqZUmkzyzb4gGSwNMUxErSXuzjNk9': '宏佳',
        'RAzN8HWUaW9LvwNWicBqEMqdmC13t7gMDNnmeVuDWmYE65arjx5': '净乐'}




    for rl in rival_user_id_list.keys():
        rows = []
        for d in day_list:
            print('for，时间：', d)
        # print(type(i))
            url1 = (f'https://sycm.taobao.com/mc/mq/rivalShop/analysis/getFlowSource/v3.json?dateRange={d}%7C{d}&'
                    f'dateType=day&pageSize=10&page=1&indexCode=uv&'
                    f'rivalUser1Id={rl}&rivalUser2Id=&device=2&marketVersion=free&'
                    f'_=1795004171625&token=4250d5999')
            url2 = (f'https://sycm.taobao.com/mc/mq/rivalShop/analysis/getCoreIndexes.json?dateRange={d}%7C{d}&'
                    f'dateType=day&'
                    f'rivalUser1Id={rl}&rivalUser2Id=&marketVersion=free&'
                    f'_=1795005924885&token=4250d5999')

            res1 = requests.get(url=url1, headers=my_json2)
            print('网络状态码：', res1.status_code, res1.json())
            time.sleep(1.5)

            res2 = requests.get(url=url2, headers=my_json2)
            print('网络状态码：',res2.status_code,res2.json())
            time.sleep(1.5)

            df = other_shop(res1.json(),res2.json(),d)
            rows.append(df)
        result = pd.concat(rows, ignore_index=True)  # 拼接所有 DataFrame
        print(result)
        result.to_excel(f'./test002{rival_user_id_list[rl]}.xlsx')




def mk_self_shop(day_list=None):

    if day_list is None:
        day_list = [yesterday_str]

    rows = []

    for d in day_list:

        print('for，时间：',d)
        url1 = (
            f'https://sycm.taobao.com/flow/v3/source/concerned/shop/v3.json?dateRange={d}%7C{d}&dateType=day&pageSize=10&page=1&order=desc&orderBy=uv&device=2&belong=all&listT=shopSource7939&randomKey=null&indexCode=uv%2CpayAmt&'
            f'_=1794924854630&token=fdb4a1cd7')
        url2 = (
            f'https://sycm.taobao.com/bda/tradinganaly/overview/get_summary.json?dateRange={d}%7C{d}&'
            f'dateType=day&device=0&token=09bad2f69&_=1795007904752')
        res1 = requests.get(url=url1, headers=my_json)
        time.sleep(1.5)
        print('网络状态码：', res1.status_code, res1.json())

        res2 = requests.get(url=url2, headers=my_json)
        time.sleep(1.5)
        print('网络状态码：', res2.status_code, res2.json())

        df = self_shop(res1.json(), res2.json(), d)
        rows.append(df)
    result = pd.concat(rows, ignore_index=True)  # 拼接所有 DataFrame
    print(result)
    result.to_excel(f'./test003千庭.xlsx')


def taobao_broadcast(data_1,data_2,day):
    my_dict = {
        '日期':day,
        '整体':0,
        '推荐': 0,
        '店铺': 0,
        '宝贝详情': 0,
        '直播关注': 0,
        '广告': 0,
        '搜索': 0,
        '商品点击人数': data_2['data']['self']['broadcastItemClickUv']['value'],
        '成交人数': data_2['data']['self']['broadcastDealUv']['value'],
        '成交金额': data_2['data']['self']['livePlayPayAmt']['value'],
    }
    for i in data_1['data']['data']:
        if i['channelOutName'] in my_dict.keys():
            my_dict[i['channelOutName']] = i['broadcastLookUv']

    pay_amt = str(data_2['data']['self']['livePlayPayAmt']['value'])
    if '.' in pay_amt:
        a_0 = pay_amt.split('.')[0]
        a_1 = pay_amt.split('.')[1]
        my_dict['成交金额'] = a_0 + '.' + a_1[0:2]

    df = pd.DataFrame(my_dict,index=[0])
    # df.to_excel(file_name)
    return df



def mk_taobao_broadcast(day_list=None):
    if day_list is None:
        day_list = [yesterday_str]

    rows = []

    for d in day_list:

        print('for，时间：',d)
    #
        url1 = (f'https://sycm.taobao.com/s_content/shop/broadcast/channel/flow/list.json?dateRange={d}%7C{d}&'
                  f'dateType=day&pageSize=10&page=1&order=desc&orderBy=broadcastLookUv&_=1795013705178&token=09bad2f69')
        url2 = (f'https://sycm.taobao.com/s_content/shop/broadcast/click/transform.json?dateType=day&dateRange={d}%7C{d}&'
                f'_=1795013705166&token=09bad2f69')
        res1 = requests.get(url=url1, headers=my_json)
        print('网络状态码：',res1.status_code,res1.json())
        time.sleep(1.5)
        # print('时间：',i)

        res2 = requests.get(url=url2, headers=my_json)
        print('网络状态码：', res2.status_code, res2.json())
        time.sleep(1.5)
        # print('时间：', i)
        #
        df = taobao_broadcast(res1.json(), res2.json(),d)
        rows.append(df)
    result = pd.concat(rows, ignore_index=True)  # 拼接所有 DataFrame
    print(result)
    result.to_excel('./test001.xlsx')


# 调用
def main():
    date_time = None
    # date_time = ['2026-12-17','2026-12-18']
    print('调用1...........')
    mk_native_friend(date_time)
    # print('调用2...........')
    # mk_self_shop(date_time)
    # print('调用3...........')
    # mk_other_shop(date_time)
    # print('调用4...........')
    # mk_taobao_broadcast(date_time)



if __name__ == "__main__":
    main()








