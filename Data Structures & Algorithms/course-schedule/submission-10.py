class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if len(prerequisites)==0:
            return True 
        adjList={}
        for course, prereq in prerequisites:
            if course not in adjList:
                adjList[course] = [] 
            if prereq not in adjList:
                adjList[prereq] = []
            adjList[course].append(prereq)

        
        visited = set()
        macroVisited = set()          #NEW: <<< mark as visited in the overall macroVisited() set 
        def dfs(adjList, node, visited):
            if node in visited:
                return False
            if adjList[node]==[]:
                return True 
            visited.add(node)
            macroVisited.add(node)    #NEW: <<< mark as visited in the overall macroVisited() set
            for neighbor in adjList[node]:
                if not dfs(adjList, neighbor, visited):
                    return False
            visited.remove(node)
            adjList[node] = [] 
            return True 

        #OLD:
        # for course_num in range(numCourses):
        #     if not dfs(adjList, course_num, visited): 
        #         return False 
        # return True 

        for k,v in adjList.items():
            if k not in macroVisited: #NEW: <<< mark as visited in the overall macroVisited() set
                if not dfs(adjList, k, visited):
                    return False
        return True 

