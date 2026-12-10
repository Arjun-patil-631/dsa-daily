#remove duplicates from sorted array
class Solution(object):
    def removeDuplicates(self, nums):
        seen=set()
        index=0
        for num in nums:
            if num not in seen:
                seen.add(num)
                nums[index]=num
                index+=1
        return index

#find the single number in an array where every element appears twice except for one
class Solution(object):
    def singleNumber(self, nums):
        xor =0
        for num in nums:
            xor=xor^num
        return xor

#majority element in an array
class Solution(object):
    def majorityElement(self, nums):
        n=len(nums)
        el=0
        cnt=0
        for num in nums:
            if cnt==0:
                cnt=1
                el=num
            elif el==num:
                cnt+=1
            else:
                cnt-=1
        cnt1=nums.count(el)
        if cnt1 > (n//2):
            return el
        return -1

#check if array is sorted and rotated
class Solution(object):
    def check(self, nums):
        count=0
        n=len(nums)
        for i in range(0, n):
                if nums[i]>nums[(i+1)% n]:
                    count+=1
        return count<=1
        
#rotate array to right by k steps
class Solution(object):
    def rotate(self, nums, k):
        n = len(nums)
        k=k%n
        nums.reverse()
        nums[:k]=reversed(nums[:k])
        nums[k:]=reversed(nums[k:])

    
#08-7-2026
#kadane's algorithm to find maximum subarray sum
class Solution(object):
    def maxSubArray(self, nums):
        max, sum=nums[0],0
        for num in nums:
            sum+=num
            if sum>max:
                max=sum
            if sum<0:
                sum=0
        return max
#2nd example of kadane's algorithm:
#correct time to buy and sell stock to maximize profit
class Solution(object):
    def maxProfit(self, prices):
        profit, min_price= 0, prices[0]
        for price in prices:
            if price<min_price:
                min_price=price
            if price-min_price>profit:
                profit=price-min_price
        return profit
        
#09-05-2026
#find the minimum in a rotated sorted array
class Solution(object):
    def findMin(self, nums):
        low, high=0, len(nums)-1
        while low<high:
            mid=(high+low)//2
            if nums[mid]>nums[high]:
                low=mid+1
            else: 
                high=mid
        return nums[low]
#or simply return min(nums) but that would be O(n) time complexity, the above solution is O(log n) time complexity

#finding peak element in an array
class Solution(object):
    def findPeakElement(self, nums):
        low, high=0, len(nums)-1
        while low<high:
            mid=(low+high)//2
            if nums[mid]>nums[mid+1]:
                high=mid
            else:
                low=mid+1
        return low      
#or simply return max(nums) but that would be O(n) time complexity, the above solution is O(log n) time complexity

#11-7-2026
#search in a 2D matrix
class Solution(object):
    def searchMatrix(self, matrix, target):
        rows=len(matrix)
        cols=len(matrix[0])
        left=0
        right=rows*cols-1

        while left<=right:
            mid=(left+right)//2
            r=mid//cols
            c=mid%cols
            value=matrix[r][c]
            if value==target:
                return True
            elif value<target:
                left=mid+1
            else:
                right=mid-1
        return False
    
#rotate a 2D matrix by 90 degrees clockwise
class Solution(object):
    def rotate(self, matrix):
        n=len(matrix)
        for i in range(n):
            for j in range(i+1, n):
                matrix[i][j], matrix[j][i]=matrix[j][i], matrix[i][j]
        for i in range(n):
            matrix[i].reverse()
    
#12-05-2026
#rearrange array such that negatives come after positives
class Solution(object):
    def rearrangeArray(self, nums):
        ans=[0]*len(nums)

        pos_ind=0
        neg_ind=1
        for num in nums:
            if num>0:
                ans[pos_ind]=num
                pos_ind+=2
                
            else: 
                ans[neg_ind]=num
                neg_ind+=2
            
        return ans

#greatest permutation of an array
class Solution(object):
    def nextPermutation(self, nums):
        index=-1
        for i in range(len(nums)-2, -1, -1):
            if nums[i]<nums[i+1]:
                index=i
                break
        if index== -1:
            nums.reverse()
            return
        for i in range(len(nums)-1,index,-1):
            if nums[i]>nums[index]:
                nums[i], nums[index]=nums[index], nums[i]
                break
        nums[index+1:]=reversed(nums[index+1:])

#13-05-2026
#find all unique triplets in the array which gives the sum of zero
#3sum problem
class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        n=len(nums)
        res=[]
        for i in range(n):
            if i>0 and nums[i]==nums[i-1]:
                continue
            j=i+1
            k=n-1
            while j<k:
                ans=nums[i]+nums[j]+nums[k]
                if ans==0:
                    res.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
                    while j<k and nums[j]==nums[j-1]:
                        j+=1
                    while j<k and nums[k]==nums[k+1]:
                        k-=1
                elif ans>0:
                    k-=1
                else:
                    j+=1
        return res
    
#14-05-2026
#best time to buy and sell stock to maximize profit
class Solution(object):
    def maxProfit(self, prices):
        profit, min_price= 0, prices[0]
        for price in prices:
            if price<min_price:
                min_price=price
            if price-min_price>profit:
                profit=price-min_price
        return profit
        
#median of two sorted arrays
class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        num=sorted(nums1+nums2)
        l=len(num)
        if l%2!=0:
            return float(num[l//2])
        else:
            return float(num[l/2]+num[l/2-1])/2

#if array is sorted then 2 sum
class Solution(object):
    def twoSum(self, numbers, target):
        i,j=0,len(numbers)-1
        while i<j:
            sum=numbers[i]+numbers[j]
            if sum==target:
                return [i+1,j+1]
            elif sum>target:
                j-=1
            else:
                i+=1
    
#21-05-2026
#reverse integer
class Solution(object):
    def reverse(self, x):
        sign=-1 if x<0 else 1
        x=abs(x)
        rev=0
        while x!=0:
            d=x%10
            rev=rev*10 + d
            x=x//10
        rev=sign*rev
        if rev<-2**31 or rev>2**31-1:
            return 0
        return rev

#24-06-2026
#cycle linked list
# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        slow=fast=head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
            if slow==fast:
                return True
        return False

#26-06-2026
#plus 1
class Solution(object):
    def plusOne(self, digits):
        num=0
        for d in digits:
            num=num*10+d
        num+=1
        return [int(ch) for ch in str(num)]
        
#28-06-2026
#daily question
#maximum element after decreasing and rearranging array
class Solution(object):
    def maximumElementAfterDecrementingAndRearranging(self, arr):
        arr.sort()
        arr[0]=1
        for i in range(1, len(arr)):
            arr[i]=min(arr[i], arr[i-1]+1)
        return arr[-1]
            
#daily question
#29-06-2026
#no of strings that appers as substring in a given string
class Solution(object):
    def numOfStrings(self, patterns, word):
        ans=0
        for pattern in patterns:
            if pattern in word:
                ans+=1
        return ans

#14-07-2026
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def sortedArrayToBST(self, nums):
        def build(left, right):
            if left > right:
                return None

            mid = (left + right) // 2

            root = TreeNode(nums[mid])
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(nums) - 1)

#04-08-2026
class Solution(object):
    def findMissingElements(self, nums):
        s=set(nums)
        ans=[]
        m=max(nums)
        l=min(nums)
        for i in range(l,m):
            if i not in s:
                ans.append(i)
        return ans

#11-08-2026
# Smallest Missing Integer Greater Than Sequential Prefix Sum
class Solution(object):
    def missingInteger(self, nums):
        total=nums[0]
        for i in range(1, len(nums)):
            if nums[i]==nums[i-1]+1:
                total+=nums[i]
            else: 
                break
        nums_set=set(nums)

        while total in nums_set:
            total+=1
        return total

#15-08-2026
#Longest Subsequence With Non-Zero Bitwise XOR
class Solution(object):
    def longestSubsequence(self, nums):
        xor=0
        has_nonzero=False
        for x in nums:
            xor ^=x
            if x!=0:
                has_nonzero=True
        if xor!=0:
            return len(nums)
        if has_nonzero:
            return len(nums)-1
        return 0

#daily question 20-08-2026
#Distribute Elements Into Two Arrays I  
class Solution:
    def resultArray(self, nums):
        arr1 = [nums[0]]
        arr2 = [nums[1]]

        for i in range(2, len(nums)):
            if arr1[-1] > arr2[-1]:
                arr1.append(nums[i])
            else:
                arr2.append(nums[i])

        return arr1 + arr2

#daily question 
#smallest stable index I
class Solution:
    def firstStableIndex(self, nums, k):
        n = len(nums)

        # suffix_min[i] = minimum from i to n-1
        suffix_min = [0] * n
        suffix_min[n - 1] = nums[n - 1]

        for i in range(n - 2, -1, -1):
            suffix_min[i] = min(nums[i], suffix_min[i + 1])

        # prefix maximum
        prefix_max = nums[0]

        for i in range(n):
            prefix_max = max(prefix_max, nums[i])

            if prefix_max - suffix_min[i] <= k:
                return i

        return -1

#daily
#Count Commas in Range
class Solution:
    def countCommas(self, n):
        return max(0, n-999)


#permutations 

class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        ans, sol = [], []
 
        def backtrack():
            if len(sol) == n:
                ans.append(sol[:])
                return
 
            for x in nums:
                if x not in sol:
                    sol.append(x)
                    backtrack()
                    sol.pop()
 
        backtrack()
        return ans

#single number II
class Solution(object):
    def singleNumber(self, nums):
        count={}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num in nums:
            if count[num] == 1:
                return num

#word pattern
class Solution(object):
    def wordPattern(self, pattern, s):
      
        words = s.split()

        if len(pattern) != len(words):
            return False

        char_to_word = {}
        word_to_char = {}

        for ch, word in zip(pattern, words):

            if ch in char_to_word:
                if char_to_word[ch] != word:
                    return False
            else:
                char_to_word[ch] = word

            if word in word_to_char:
                if word_to_char[word] != ch:
                    return False
            else:
                word_to_char[word] = ch

        return True

#minimum changes to make a string beautiful
int minChanges(char* s) {
    int count = 0;
    for (int i = 0; s[i] != '\0'; i += 2) {
        if (s[i] != s[i + 1]) {
            count++;
        }
    }
    return count;
}

# 3sum closet
class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()
        n = len(nums)

        closest = nums[0] + nums[1] + nums[2]

        for i in range(n - 2):
            left = i + 1
            right = n - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                # Update closest sum
                if abs(total - target) < abs(closest - target):
                    closest = total

                # Move pointers
                if total < target:
                    left += 1
                elif total > target:
                    right -= 1
                else:
                    return total

        return closest

#word break
class Solution(object):
    def wordBreak(self, s, wordDict):
        
        words = set(wordDict)
        n = len(s)

        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(1, n + 1):
            for j in range(i):
                if dp[j] and s[j:i] in words:
                    dp[i] = True
                    break

        return dp[n]


#Distribute candies
class Solution(object):
    def distributeCandies(self, candyType):
        candies=set(candyType)
        m=len(candies)
        n=(len(candyType))/2
        if n<=m:
            return n
        else:
            return m

#arraychange

class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for a, b in operations:
            idx = pos[a]
            nums[idx] = b

            pos[b] = idx
            del pos[a]

        return nums

        