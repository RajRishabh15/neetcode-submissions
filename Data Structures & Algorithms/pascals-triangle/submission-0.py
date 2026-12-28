class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        ans=[]
        for i in range(numRows):
            rows=[1]*(i+1)
            for j in range(1,i):
                rows[j]=ans[i-1][j-1]+ans[i-1][j]
            ans.append(rows)
        return ans