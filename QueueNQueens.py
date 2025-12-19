from queue import Queue
from random import randint
#for time comparison between different n values.
import time

class Node:
    """ Node class to represent the state """

    #makes the node, which contains its name, the list of positions, its parent location, and how many violations the code has.
    def __init__(self, name: str, values, parent): 
        self.state = name
        self.itemo = values
        self.parent = parent
        self.violations = 0
        
    #A getter for the item list for a given node.    
    def get_items(self):
      return self.itemo
    
    #Converts the items from a double list to a single list.
    def cultivate_items(self):
      current_list = []
      current_list2 = []
      current_list2.append(self.get_items())
                
      for i in range(0,len(current_list2[0])):
        current_list.append(current_list2[0][i])
      return current_list
    
    # Generate children by swapping the first element with others
    def permutations(self) -> list:
        current_list = []
        current_list2 = []
        current_list2.append(self.itemo)
        for i in range(0,len(current_list2[0])):
          current_list.append(current_list2[0][i])
          
        children = []
        for i in range(1, len(current_list)):
            new_items = current_list.copy()
            
            new_items[0], new_items[i] = new_items[i], new_items[0]
            
            children.append(new_items)
            
        return children

    #makes a list of the generated children  
    def generate_children(self) -> list:
      alist = [Node(permutation, permutation, self) for permutation in self.permutations()]
      return alist
      
    #Increases the violation attribute of a node when one is detected  
    def set_violations(self):
      self.violations = self.violations + 1
      
    #Returns the amount of violations a node has  
    def get_violations(self):
      return self.violations

class Graph:
    """ Graph class to represent the problem """

    def __init__(self, initial_state: Node, listed_values):
        self.initial_state = initial_state
        self.items = listed_values
        self.visited = []
        
    #checks to see if the given tiles are equal. If so, the function to increase the violation is called.    
    def check_violation(self, tree_node, guessed_queen, covered):
      if guessed_queen == covered:
        tree_node.set_violations()
              
    #Solves the problem.      
    def solve(self):
        #makes queue
        q = Queue()
        
        #Collects items
        current_list = self.initial_state.cultivate_items()
        
        #checks violations
        num_items = len(current_list)
        for i in range(1, num_items):
          for j in range (0,i):
            
            #top diagional
            if current_list[j] + i - j < num_items:
              self.check_violation(self.initial_state, current_list[i], current_list[j] + i-j)
            
            #bottom diagional
            if current_list[j] - i + j >= 0:
              self.check_violation(self.initial_state, current_list[i], current_list[j] - i+j)
              
            #horizontal
            self.check_violation(self.initial_state, current_list[i], current_list[j])
        
        #puts item in queue
        q.put(self.initial_state)

        #Technecally never ends. Keeps creating and ordering the child nodes untill a solution is found. Does this by bredth first search, ordered in the que by the violation counter.
        while not q.empty():
            #gets node from queue
            current_node = q.get()
            
            #checks if node is the solution, adds to viewed list if not.
            if current_node.get_violations() == 0:
                return current_node.state, len(self.visited)

            self.visited.append(current_node.state)

            #makes child nodes
            children = current_node.generate_children()
            
            ordered = []
            
            #This section checks each child for their violations
            for child in children:
              if child.state not in self.visited:
                #gets's child's items
                current_list = child.cultivate_items()
                
                #checks child violations
                num_items = len(current_list)
                i = 1
                for i in range(1, num_items):
                  j = 0
                  for j in range (0,i):
                    
                    #top diagional
                    if current_list[j] + i - j < num_items:
                      self.check_violation(child, current_list[i], current_list[j] + i-j)
                      
                    #bottom diagional
                    if current_list[j] - i + j >= 0:
                      self.check_violation(child, current_list[i], current_list[j] - i + j)
                    
                    #horizontal
                    if current_list[j] == current_list[i]:
                      self.check_violation(child, current_list[i], current_list[j])
               
                #Adds child to the list based on their violations
                if len(ordered) == 0:
                  ordered.append(child)
                else:
                  templength = len(ordered)
                  for p in range(0,len(ordered)):
                    if child.get_violations() < ordered[p].get_violations():
                      ordered.insert(p, child)
                      break
                  if len(ordered) == templength:
                    ordered.append(child)      
              
            #This section adds the q values into the ordered list so that the entire list is ordered by their violations. By having it <=, that should make it breadth search because it will put the same row values in front of the newly generated children.
            
            #Doing some testing, especially at higher n values, it seems like < would be better. For example, at chosen = 30, the difference is 76 vs 81. I think this extra processes saved is due to removing the action of going across first instead of looking at the new values created. This might mean that doing a depth search would be better for this type of problem. I, however, said I was going to try and do a breadth search and I'm too scared of breaking everything to make it more efficient. 
            while not q.empty():
              queueValue = q.get()
              templength = len(ordered)
              for p in ordered:
                counter = 0
                if queueValue.get_violations() <= ordered[counter].get_violations():
                  ordered.insert(counter, queueValue)
                  counter += 1
                  break
                counter += 1
              if len(ordered) == templength:
                ordered.append(queueValue)
            
            #this one puts everything back into the queue to continue the cycle.  
            for item in ordered:
              q.put(item)

        return None

if __name__ == "__main__":
  chosen = randint(4, 36)
  print("random value is ")
  print(chosen)
  
  #chosen = 38
  counter = 0
  alist = []
  for i in range(0, chosen):
    alist.append(counter)
    counter += 1
  initial_state = Node(alist, alist, None)
  graph = Graph(initial_state, alist)
  print("The solution is this: ")
  #start = time.time()
  
  print(graph.solve())
  
  #end = time.time()
  
  #print(end - start)