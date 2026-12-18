# -*- coding: utf-8 -*-
"""
Created on Wed Jan  8 13:43:35 2025

Author identifier withheld in review copy
"""
class ItemList():
    def __init__(self):
        self.name = ''
        self.cost = 0
        self.Q= 0
        self.next = None
        
#binary search tree  
class BST():
    def __init__(self):
        self.name = ''
        self.cost = 0 
        self.Q = 0
        self.llink = None
        self.rlink = None

class Queue():
    def __init__(self):
        self.name = ''
        self.cost = 0
        self.Q = 0
        self.next = None
        
class mwayTree:
    def __init__(self, max_size=10):  # 預設 MAX 大小為 10
        self.iD = 0
        self.n = 0
        self.name = [0] * max_size
        self.cost = [0] * max_size
        self.Q = [0] * max_size
        self.link = [None] * max_size
        
        
class Maxheap():
    def __init__(self):
        self.name = ''
        self.cost = 0
        self.Q = 0
        self.summ = 0


class PurchaseTicket:
    def __init__(self):
        # 初始化全域變數為實例屬性
        self.top = None  # 堆疊的起始節點
        self.front = None  # 佇列的起始節點
        self.rear = None  # 佇列的結束節點
        self.root = None  # 二元搜尋樹的根節點
        self.MAX = 100
        self.MAX_V = 100
        self.last_index = 0
        self.heap_tree = [None] * self.MAX_V
        self.root2 = None  # 假設此為 FM 的 root
        self.node = None
        self.ptr = None
        self.prev = None
        self.parent = None
        self.total2 = 0
        self.total1 = 0
        self.total = 0

    # 堆疊功能
    def add_stack(self, item, cost, Q):
        ptr = ItemList()
        ptr.name = item
        ptr.cost = cost
        ptr.Q = Q
        ptr.next = self.top
        self.top = ptr

    def delete_stack(self, d_item):
        if self.top is None:
            print("清單是空的")
            return

        if d_item == self.top.name:  # 刪除第一個節點
            self.top = self.top.next
            return

        ptr = self.top
        current = self.top.next
        while current is not None:
            if current.name == d_item:
                ptr.next = current.next
                print(f"該門票 {d_item} 已被刪除")
                return
            ptr = current
            current = current.next

        print(f"沒有找到該門票: {d_item}")

    def modify_stack(self, modify_item):
        if self.top is None:
            print("清單是空的")
            return
    
        current = self.top
        newname, newcost, newQ = self.changeitem()
        if newname is None:
            print("已取消修改")
            return
    
        while current is not None:
            if current.name == modify_item:
                current.name = newname
                current.cost = newcost
                current.Q = newQ
                print(f"門票 {modify_item} 已修改成: {newname}, 金額: ${newcost}, 數量: {newQ}")
                break
            current = current.next
            break
    
        print(f"沒有找到該門票: {modify_item}")

        
    def list_stack(self):
        count = 1
        total = 0
        
        if self.top is None:
            print("清單內沒有東西")
        else:
            ptr = self.top 
            print("清單內容:")
            while ptr is not None:
                print(f'{count}. {ptr.name}')
                print(f' {ptr.Q}張 * ${ptr.cost}')
                money = ptr.cost * ptr.Q
                print(f' 金額: ${money}')
                count += 1
                total += money
                ptr = ptr.next

            count -= 1
            print()
            print(f'共有{count}筆資料')
            print(f'總金額: ${total}')

    def changeitem(self):
        while True:
            print("若不想修改，輸入 'exit'")
            newname = input('輸入修改門票名稱: ').strip()
            if not newname:
                print("門票名稱不能為空！")
                continue
            if newname.lower() == 'exit':
                return None, None, None
                break
    
            try:
                newcost = int(input('輸入修改金額: '))
                newQ = int(input('輸入修改數量: '))
            except ValueError:
                print("請輸入有效的數字！")
                continue
            return newname, newcost, newQ
            break
    
    #queue
    def enqueue(self, item, cost, Q):
        ptr = Queue()
        ptr.name = item
        ptr.cost = cost
        ptr.Q = Q
        if self.rear is None:
            self.front = ptr
            self.rear = ptr
        else:
            self.rear.next = ptr
            self.rear = ptr

    def dequeue(self, d_item):
        if self.front is None:
            return

        if d_item == self.front.name:  # 刪除第一個節點
            self.front = self.front.next
            if self.front is None:  # 若佇列變空，更新 rear
                self.rear = None
            return

        ptr = self.front
        current = self.front.next
        while current is not None:
            if current.name == d_item:
                ptr.next = current.next
                print(f"該門票 {d_item} 已被刪除")
                return
            ptr = current
            current = current.next

        print(f"沒有找到該門票: {d_item}")

    def modify_queue(self, modify_item):
        if self.front is None:
            return

        current = self.front
        newname, newcost, newQ = self.changeitem()
        while current is not None:
            if current.name == modify_item:
                current.name = newname
                current.cost = newcost
                current.Q = newQ
                print(f"門票 {modify_item} 已修改成: {newname}, 金額: ${newcost}, 數量: {newQ}")
                return
            current = current.next

        print(f"沒有找到該門票: {modify_item}")
        
    def list_queue(self):
        count = 1
        total2 = 0
        
        if self.front is None:
            print("清單內沒有東西")
        else:
            ptr2 = self.front
            print("清單內容:")
            while ptr2 is not None:
                print(f'{count}. {ptr2.name}')
                print(f'   {ptr2.Q}張 * ${ptr2.cost}')
                money = ptr2.cost * ptr2.Q
                print(f'   金額: ${money}')
                count += 1
                total2 += money
                ptr2 = ptr2.next

            count -= 1
            print()
            print(f'共有{count}筆資料')
            print(f'總金額: ${total2}')
    
    
    #binary tree
    def search(self, target):
        node2 = self.root
        while node2 is not None:
            if target == node2.name:
                return node2
            elif target < node2.name:
                node2 = node2.llink
            else:
                node2 = node2.rlink
        return None

    def insert(self, item, cost, Q):
        self.access(item, cost, Q)

    def delete_f(self, d_item):
        if self.root is None:
            return

        self.removing(d_item)

    def removing(self, name):
        del_node2 = self.search(name)
        if del_node2 is None:
            return

        if del_node2.llink is not None or del_node2.rlink is not None:
            del_node2 = self.replace_bin(del_node2)
        else:
            if del_node2 == self.root:
                self.root = None
            else:
                self.connect(del_node2, 'n')
        print(f" {name} 票已刪除")

    def replace_bin(self, node2):
        re_node2 = self.search_re_r(node2.rlink)
        if re_node2 is None:
            re_node2 = self.search_re_l(node2.llink)

        if re_node2.rlink is not None:
            self.connect(re_node2, 'r')
        elif re_node2.llink is not None:
            self.connect(re_node2, 'l')
        else:
            self.connect(re_node2, 'n')

        node2.name = re_node2.name
        node2.cost = re_node2.cost
        return re_node2

    def connect(self, node2, link):
        parent = self.search_p(node2)
        if node2.name < parent.name:
            if link == 'r':
                parent.llink = node2.rlink
            elif link == 'l':
                parent.llink = node2.llink
            else:
                parent.llink = None
        elif link == 'r':
            parent.rlink = node2.rlink
        elif link == 'l':
            parent.rlink = node2.llink
        else:
            parent.rlink = None

    def search_re_r(self, node2):
        re_node2 = node2
        while re_node2 is not None and re_node2.llink is not None:
            re_node2 = re_node2.llink
        return re_node2

    def search_re_l(self, node2):
        re_node2 = node2
        while re_node2 is not None and re_node2.rlink is not None:
            re_node2 = re_node2.rlink
        return re_node2

    def search_p(self, node2):
        parent = self.root
        while parent is not None:
            if node2.name < parent.name:
                if node2.name == parent.llink.name:
                    return parent
                parent = parent.llink
            elif node2.name == parent.rlink.name:
                return parent
            else:
                parent = parent.rlink
        return None

    def access(self, item, cost, Q):
        if self.search(item) is not None:
            print(f" {item} 票已存在")
            return

        ptr = BST()
        ptr.name = item
        ptr.cost = cost
        ptr.Q = Q
        ptr.llink = None
        ptr.rlink = None

        if self.root is None:
            self.root = ptr
        else:
            node2 = self.root
            prev = None
            while node2 is not None:
                prev = node2
                if ptr.name < node2.name:
                    node2 = node2.llink
                else:
                    node2 = node2.rlink

            if ptr.name < prev.name:
                prev.llink = ptr
            else:
                prev.rlink = ptr

    def modify_bin(self, name):
        if self.root is None:
            print("清單是空的")
            return
    
        node2 = self.search(name)
        if node2 is None:
            print(f"未找到門票: {name}")
            return
    
        newname, newcost, newQ = self.changeitem()
        node2.name = newname
        node2.cost = newcost
        node2.Q = newQ
        print(f"門票 {name} 已修改成: {newname}, 金額: ${newcost}, 數量: {newQ}")
    
        input("修改完成，按 Enter 返回首頁...")
        return

    def search_item(self):
        if self.root is None:
            print("購物車裡還沒有門票喔！")
            return

        name = input("選擇想要搜尋的門票編號: ")
        node2 = self.search(name)
        if node2 is None:
            print("門票未找到")
        else:
            print(f"門票名稱: {node2.name}")
            print(f"門票價格: {node2.cost}")
            print(f"門票數量: {node2.Q}")
            print(f"門票總金額: {node2.cost * node2.Q}")
            
    #mwaytree
    
    def insert_fm(self, item, cost, Q):
        self.createm(item, cost, Q)
        print()
    
    def createm(self, num, cost, Q):
        ans = 0
        i = 0

        if self.root2 is None:
            self.initialm()
            self.ptr.name[1] = num
            self.ptr.cost[1] = cost
            self.ptr.Q[1] = Q
            self.ptr.n += 1
            self.root2 = self.ptr
        else:
            ans = self.search_num(num)
            if ans != 0:
                pass
            else:
                self.node = self.search_node(num)
                if self.node is not None:
                    i = 1
                    while i < self.MAX - 1:
                        if num < self.node.name[i]:
                            break
                        i += 1
                    self.moveright(i, num, cost, Q)
                else:
                    self.initialm()
                    self.ptr.name[1] = num
                    self.ptr.cost[1] = cost
                    self.ptr.Q[1] = Q
                    self.ptr.n += 1
                    i = 1
                    while i < self.MAX:
                        if num < self.prev.name[i]:
                            break
                        i += 1
                    self.prev.link[i - 1] = self.ptr
                    
    def initialm(self):
        self.ptr = mwayTree(max_size=self.MAX)
        for i in range(self.MAX):
            self.ptr.link[i] = None

        self.ptr.n = 0

    def search_num(self, num):
        """搜尋指定數字是否存在於 M 路樹中"""
        self.node = self.root2
        while self.node is not None:
            self.parent = self.prev
            self.prev = self.node
            i = 1
            done = False
            while i <= self.node.n:
                if num == self.node.name[i]:
                    return i
                if num < self.node.name[i]:
                    self.node = self.node.link[i - 1]
                    done = True
                    break
                i += 1
            if not done:
                self.node = self.node.link[i - 1]
        return 0

    def search_node(self, num):
        node_temp = self.root2
        while node_temp is not None:
            if node_temp.n < self.MAX - 1:
                return node_temp
            else:
                i = 1
                done = False
                while i < self.MAX:
                    if node_temp.n < i:
                        break
                    if num < node_temp.name[i]:
                        node_temp = node_temp.link[i - 1]
                        done = True
                        break
                    i += 1
                if not done:
                    node_temp = node_temp.link[i - 1]
        return node_temp

    def moveright(self, index, num, cost, Q):
        i = self.node.n + 1
        while i > index:
            self.node.name[i] = self.node.name[i - 1]
            self.node.cost[i] = self.node.cost[i - 1]
            self.node.Q[i] = self.node.Q[i - 1]
            self.node.link[i] = self.node.link[i - 1]
            i -= 1
        self.node.name[i] = num
        self.node.cost[i] = cost
        self.node.Q[i] = Q

        if self.node.link[i - 1] is not None and self.node.link[i - 1].name[1] > num:
            self.node.link[i] = self.node.link[i - 1]
            self.node.link[i - 1] = None
        self.node.n += 1
        
    def show_fm(self):
        if self.root2 == None:
            print("\n No data found! \n")
        else:
            self.id_seq = "a"
            self.preorder_id(self.root2)
            print("\n The data of M-way search tree is listing below: ")
            print("--------------------------------------------")
            self.preorder_num(self.root2)
            print("--------------------------------------------")
            
    def preorder_id(self, tree):
        if tree != None:
            tree.iD = self.id_seq
            self.id_seq = chr(ord(self.id_seq) + 1)
            for i in range(tree.n + 1):
                self.preorder_id(tree.link[i])
                
    def preorder_num(self, tree):
        i = 0
        link_id = ""
        
        if tree != None:
            if tree.link[0] == None:
                link_id = '0'
            else:
                link_id = tree.link[0].iD
            print("%s, %d, %s" % (tree.iD, tree.n, link_id), end="")
            for i in range(1, tree.n + 1):
                if tree.link[i] == None:
                    link_id = '0'
                else:
                    link_id = tree.link[i].iD
                print(" , (%s, %s, %s, %s)" % (tree.name[i], tree.cost[i], tree.Q[i], link_id), end="")
                i += 1
            print()
            for i in range(tree.n + 1):
                self.preorder_num(tree.link[i])
                
    def delete_fm(self, del_item):
        if self.root2 is None:
            pass
        else:
            ans = self.search_num(del_item)
            if ans == 0:
                pass
            else:
                self.removesm(self.node, ans)
                
    def removesm(self, node_temp, location):
        """Remove item from M-way tree and adjust structure."""
        self.node = node_temp
        self.replace = self.find_next(self.node.link[location])
        
        if self.replace is None:
            self.replace = self.find_prev(self.node.link[location - 1])
            if self.replace is None:
                self.moveleft(location)
                self.replace = self.node
                if self.node.n == 0:
                    if self.node == self.root2:
                        self.root2 = None
                    else:
                        for i in range(self.parent.n + 1):
                            if self.node == self.parent.link[i]:
                                self.parent.link[i] = None
                                break
            else:
                self.node.name[location] = self.replace.name[self.replace.n]
                self.node.cost[location] = self.node.cost[self.replace.n]
                self.node.Q[location] = self.node.Q[self.replace.n]
                self.parent = self.prev
                self.removesm(self.replace, self.replace.n)
        else:
            self.node.name[location] = self.replace.name[1]
            self.node.cost[location] = self.node.cost[1]
            self.node.Q[location] = self.node.Q[1]
            self.parent = self.prev
            self.removesm(self.replace, 1)

    def moveleft(self, index):
        """Move data left in M-way tree structure."""
        for i in range(index, self.node.n):
            self.node.name[i] = self.node.name[i + 1]
            self.node.cost[i] = self.node.cost[i + 1]
            self.node.Q[i] = self.node.Q[i + 1]
            self.node.link[i] = self.node.link[i + 1]
        self.node.n -= 1
    
    def find_prev(self, node_temp):
        """Find previous node in M-way tree."""
        self.prev = self.node
        if node_temp is not None:
            while node_temp.link[self.MAX - 1] is not None:
                self.prev = node_temp
                node_temp = node_temp.link[self.MAX - 1]
        return node_temp
    
    def find_next(self, node_temp):
        """Find next node in M-way tree."""
        self.prev = self.node
        if node_temp is not None:
            while node_temp.link[0] is not None:
                self.prev = node_temp
                node_temp = node_temp.link[0]
        return node_temp
    
                    
    def modify_m(self, modify_item, newname, newcost, newQ):
        self.delete_fm(modify_item)
        self.insert_fm(newname, newcost, newQ)
        print(f"門票 {modify_item} 已修改為: {newname}, 價格: {newcost}, 數量: {newQ}")

        input("修改完成，按 Enter 返回首頁...")
        return  # 同樣可以結束方法並返回首頁

#Maxheap
    def insert_heap(self, item, cost, Q):
        if self.last_index >= self.MAX_V - 1:
            return
        thing = Maxheap()
        thing.name = item
        thing.cost = cost
        thing.Q = Q
        thing.summ = Q * cost

        self.create_heap(thing)
        
    def create_heap(self, id_temp):
        self.last_index += 1
        self.heap_tree[self.last_index] = id_temp
        self.adjust_heap(self.heap_tree, self.last_index)
        
    def adjust_heap(self, temp, index):
        while index > 1:
            if temp[index].summ <= temp[index // 2].summ:
                break
            else:
                self.exchange(temp, index, index // 2)
            index //= 2
            
    def exchange(self, arr, id1, id2):
        id_temp = arr[id1]
        arr[id1] = arr[id2]
        arr[id2] = id_temp
    
    def display_heap(self):
        """Display the heap structure and prompt for sorting option."""
        if self.last_index < 1:
            print(" no number to show")
        else:
            print("1.總金額由小至大排列")
            print("2.總金額由大至小排列")
            option = input("Choice: ")
            print()
            self.show_heap(option)

    def show_heap(self, op):
        """Show heap items sorted by total amount in ascending or descending order."""
        heap_temp = [i for i in self.heap_tree]     
        c_index = self.last_index - 1
        while c_index > 0:
            self.exchange(heap_temp, 1, c_index + 1)
            self.adjust_d(heap_temp, 1, c_index)
            c_index -= 1
        if op == '1':
            for c_index in range(1, self.last_index + 1):
                print('餐點名稱: %s' % heap_temp[c_index].name)
                print('數量: %-5s 售價: %-8s 總額: %-8s' % (heap_temp[c_index].Q, heap_temp[c_index].cost, heap_temp[c_index].summ))
        elif op == '2':
            c_index = self.last_index
            while c_index > 0:
                print('餐點名稱: %s' % heap_temp[c_index].name)
                print('數量: %-5s 售價: %-8s 總額: %-8s' % (heap_temp[c_index].Q, heap_temp[c_index].cost, heap_temp[c_index].summ))
                c_index -= 1
    
    def adjust_d(self, temp, index1, index2):
        """Adjust the heap to maintain the max-heap property."""
        id_temp = temp[index1].summ
        id_name = temp[index1].name
        id_cost = temp[index1].cost
        id_Q = temp[index1].Q
        index_temp = index1 * 2
        while index_temp <= index2:
            if index_temp < index2 and temp[index_temp].summ < temp[index_temp + 1].summ:
                index_temp += 1
            if id_temp >= temp[index_temp].summ:
                break
            else:
                temp[index_temp // 2].summ = temp[index_temp].summ
                temp[index_temp // 2].cost = temp[index_temp].cost
                temp[index_temp // 2].Q = temp[index_temp].Q
                temp[index_temp // 2].name = temp[index_temp].name
                index_temp *= 2
        temp[index_temp // 2].summ = id_temp
        temp[index_temp // 2].cost = id_cost
        temp[index_temp // 2].Q = id_Q
        temp[index_temp // 2].name = id_name
    

    def delete_heap(self, id_temp):
        del_index = self.search_heap(id_temp)
        if del_index == 0:
            pass
        else:
            self.removes_heap(del_index)

    def removes_heap(self, index_temp):
        self.heap_tree[index_temp].name = self.heap_tree[self.last_index].name
        self.heap_tree[index_temp].cost = self.heap_tree[self.last_index].cost
        self.heap_tree[index_temp].Q = self.heap_tree[self.last_index].Q
        self.heap_tree[index_temp].summ = self.heap_tree[self.last_index].summ
        self.heap_tree[self.last_index] = Maxheap()
        self.last_index -= 1
        if self.last_index > 1:
            if (
                self.heap_tree[index_temp].summ
                > self.heap_tree[self.last_index].summ
                and index_temp > 1
            ):
                self.adjust_heap(self.heap_tree, index_temp)
            else:
                self.adjust_d(self.heap_tree, index_temp, self.last_index - 1)

    def search_heap(self, id_temp):
        for c_index in range(1, self.last_index + 1):
            if id_temp == self.heap_tree[c_index].name:
                return c_index
        return 0

    def modify_heap(self, delename, newname, newcost, newQ):
        self.delete_heap(delename)
        self.insert_heap(newname, newcost, newQ)
