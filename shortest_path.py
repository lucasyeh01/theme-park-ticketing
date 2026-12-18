# -*- coding: utf-8 -*-
"""
Created on Wed Jan  8 11:51:21 2025

Author identifier withheld in review copy
"""

import sys

class ShortestPath:
    def __init__(self):
        self.A = []
        self.D = []
        self.S = []
        self.P = []
        self.N = 0
        self.VISITED = 1
        self.NOTVISITED = 0
        self.Infinite = float('inf')
        self.source = None
        self.sink = None
        self.Stack = []
        self.top_sp = -1
        self.MAX_V = 100

    def init(self, filepath='sh_path_new.dat'):
        try:
            with open(filepath, 'r') as inputStream:
                self.N = int(inputStream.readline().strip())
                self.A = [[self.Infinite] * (self.N + 1) for _ in range(self.N + 1)]
                for line in inputStream:
                    try:
                        i, j, weight = map(int, line.strip().split())
                        self.A[i][j] = weight
                    except ValueError:
                        break
        except FileNotFoundError:
            print("File not found.")
            sys.exit(1)

        self.source = int(input('請輸入現在位置(1-{}): '.format(self.N)))
        self.sink = int(input('請輸入想到達的地點(1-{}): '.format(self.N)))

        self.D = [self.Infinite] * (self.N + 1)
        self.S = [self.NOTVISITED] * (self.N + 1)
        self.P = [0] * (self.N + 1)

        for i in range(1, self.N + 1):
            self.D[i] = self.A[self.source][i]
            self.P[i] = self.source
        self.S[self.source] = self.VISITED
        self.D[self.source] = 0

    def access_SP(self):
        for _ in range(2, self.N + 1):
            t = self.minD()
            self.S[t] = self.VISITED
            for i in range(1, self.N + 1):
                if self.S[i] == self.NOTVISITED and self.D[t] + self.A[t][i] < self.D[i]:
                    self.D[i] = self.D[t] + self.A[t][i]
                    self.P[i] = t

    def output_path(self):
        if self.sink == self.source or self.D[self.sink] == self.Infinite:
            print("\n不能輸入兩個相同的分店喔！")
            return

        print("\n從 Place:{} 到 Place:{} 的最短路徑為:".format(self.source, self.sink))
        print('Place{}'.format(self.source), end='')
        node = self.sink
        while node != self.source:
            self.Push(node)
            node = self.P[node]
        while self.top_sp >= 0:
            node = self.Pop()
            Akm = self.A[self.P[node]][node]
            print(" --{}km--> Place{}".format(Akm, node), end='')
        print("\n總共長度為: {}km".format(self.D[self.sink]))

    def minD(self):
        minimum = self.Infinite
        t = 0
        for i in range(1, self.N + 1):
            if self.S[i] == self.NOTVISITED and self.D[i] < minimum:
                minimum = self.D[i]
                t = i
        return t

    def Push(self, value):
        if self.top_sp >= self.MAX_V:
            print("很抱歉，這不在地圖中喔！")
        else:
            self.top_sp += 1
            self.Stack.append(value)

    def Pop(self):
        if self.top_sp < 0:
            print("Stack is empty!")
            sys.exit(1)
        temp = self.Stack[self.top_sp]
        self.top_sp -= 1
        return temp
