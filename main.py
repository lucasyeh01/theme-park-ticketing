# -*- coding: utf-8 -*-
"""
Created on Wed Jan  8 01:21:55 2025

Author identifier withheld in review copy
"""


# -*- coding: utf-8 -*-
"""
Created on Fri Dec 30 12:43:18 2022

Author identifier withheld in review copy
"""

import sys
import re
from shortest_path import ShortestPath
from purchase_ticket import PurchaseTicket


def main():
    sp = ShortestPath()
    pt = PurchaseTicket()
    global top
    global current

    while True:
        print()
        print("     遊樂園訂票系統      ")
        print()
        print("請選擇服務項目:")
        print("1.加入門票")
        print("2.刪除門票")
        print("3.修改門票")
        print("4.搜尋清單")
        print("5.顯示清單")
        print("6.遊樂設施距離查詢")
        print("7.離開")
        
        try:
            option = int(input("Choice: "))
        except ValueError:
            print("Not a correct number.")
            print("Try again.\n")
            main()
        print()
        
        if option == 1:
            menu_id = ['a','b','c']
            ticket = ['成人票','孩童及敬老票','團體票']
            print('編號','   門票名稱')
            for i in range(3):  
               print(menu_id[i]+'     ' +ticket[i])
            
            item = input('輸入門票編號:')
            if not re.match("^[a-c]*$", item):
                print("無此編號!")
                item = input('輸入門票名稱:')
                
            cost = int(input('輸入門票金額:'))
            Q = int(input('輸入購買門票數量:'))   
            pt.add_stack(item, cost, Q)
            pt.insert(item,cost,Q)
            pt.enqueue(item,cost,Q)
            pt.insert_fm(item,cost,Q)
            pt.insert_heap(item,cost,Q)
            print(item + " 票已加入訂單")
            
            
        elif option == 2:
            d_item = input('輸入要刪除的門票名稱:')
            pt.delete_stack(d_item)
            pt.dequeue(d_item)
            pt.delete_f(d_item)
            pt.delete_fm(d_item)
            pt.delete_heap(d_item)
            
        elif option == 3:
            modify_item = input('輸入要修改的門票名稱:')
            pt.modify_stack(modify_item)
            pt.modify_queue(modify_item)
            pt.modify_bin(modify_item)
            pt.modify_m(modify_item)
            pt.modify_heap(modify_item)
            
        elif option == 4:
            print("     搜尋清單    ")
            print("1.搜尋門票名稱")
            print("2.回首頁")
            try:
                option_4 = int(input("Choice: "))
            except ValueError:
                print("Not a correct number.")
                print("Try again.\n")
                main()
            if option_4 == 1:
                pt.search_item()
            elif option_4 == 2:
                main()
            
        elif option == 5:
            print("    顯示清單   ")
            print("1.由先至後")
            print("2.由後至先")
            print('3.以金額排列')
            print("4.回首頁")
            print("================")
            try:
                option_2 = int(input("Choice: "))
            except ValueError:
                print("Not a correct number.")
                print("Try again.\n")
                main()
            
            if option_2 == 1:
                pt.list_queue()
            elif option_2 == 2:
                pt.list_stack()
            elif option_2 == 3:
                pt.display_heap()
            else:
                main()
            
        elif option == 6:
            print("  遊樂設施距離查詢  ")
            print("1.最佳路徑")
            print("2.回首頁")
            print("================")
            try:
                option_3 = int(input("Choice: "))
            except ValueError:
                print("Not a correct number.")
                print("Try again.\n")
            if option_3 == 1:
                sp.init(filepath='sh_path_new.dat')
                sp.access_SP()
                sp.output_path()
            elif option_3 == 2:
                main()
            
        elif option == 7:
            sys.exit(0)

main()
