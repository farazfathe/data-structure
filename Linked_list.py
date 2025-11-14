class element: 
    def __init__(self,data):
        self.data = data 
        self.next = None 

class LinkedList: 
    def __init__(self):
        self.head = None 
        self.tail = None  
    
    def delete_begining(self): 
        if self.head is None: 
            print("no element")
            return
        elif self.head == self.tail: 
            self.head = self.tail = None 
        else: 
            self.head = self.head.next
        
    def delete_postion(self, index): 
        if self.head is None: 
            return
        elif index == 0: 
            self.delete_begining()
            return
        currrent = self.head
        for i in range(index - 1): 
            if currrent is None or currrent.next is None: 
                raise IndexError("postion out of bond")
            currrent = currrent.next 
            if currrent.next == self.tail: 
                currrent = self.tail
            currrent.next = currrent.next.next 
    
    def Insert_begining(self, new_data):
        new_node = element(new_data)
        if self.head is None: 
            self.head = self.tail = new_node
        else: 
            new_node.next = self.head
            self.head = new_node
        
    def insert_position(self, new_data, index): 
        new_node = element(new_data)
        
        if index == 0: 
            self.Insert_begining(new_data)
            return
        current = self.head 
        for i in range(index-1):
            if current is None: 
                raise IndexError("postion out of bond")
            current = current.next
            new_node.next = current.next 
            current.next = new_node
            if new_node.next is None: 
                self.tail = new_node
            
    def traversal(self): 
        current = self.head
        while current: 
            print(current.data)
            current.next
        print("Null")
        
    def search(self,key): 
        current = self.head 
        while current: 
            if current.data == key: 
                return True 
            else:
                current = current.next 
        return False
    
    def reverse(self): 
        previous = None 
        Current = self.head 
        self.tail = self.head
        while Current: 
            next_node = Current.next
            Current.next = previous
            previous = Current 
            Current = next_node
        self.head = previous
        
        
class DoubleLinkList(): 
    pass 
