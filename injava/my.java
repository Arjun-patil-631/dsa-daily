//06-08
//Daily question
//3345. Smallest Divisible Digit Product I
class Solution {
    public int smallestNumber(int n, int t) {
        while(true){
        int temp=n;
        int pro=1;
        while(temp>0){
            pro*=temp%10;
            temp/=10;
        }
        if(pro%t==0)
            return n;
        else
            n++;
        }
    }
}


//07-08
//majority element : which occurs more than n/2 in an array
//By boyer Moore algorithm
class Solution {
    public int majorityElement(int[] nums) {
        int element=0, count=0;
        for(int num: nums){
            if(count==0)
                element=num;
            if(num==element)
                count++;
            else
                count--;
        }
        return element;
    }
}

//09-08
//search insert
class Solution {
    public int searchInsert(int[] nums, int target) {
        int i=0, j=nums.length-1;
        int mid;
        while(i<=j){
            mid=i+(j-i)/2;
            if(nums[mid]==target)
                return mid;
            if(nums[mid]<target)
                i=mid+1;
            if(nums[mid]>target)
                j=mid-1;
        }
        return i;
    }
}

//11-08-2026
// Smallest Missing Integer Greater Than Sequential Prefix Sum
class Solution {
    public int missingInteger(int[] nums) {
        int total=nums[0];

        for(int i=1; i<nums.length; i++){
            if(nums[i]==nums[i-1]+1){
                total+=nums[i];
            }
            else{
                break;
            }
        }
        //store all numbers in a hash set
        HashSet<Integer>set=new HashSet<>();

        for(int num : nums){
            set.add(num);
        }

        //find the smallest missing integer
        while(set.contains(total)){
            total++;
        }

        return total;
    }
}

// daily question 
// Check Divisibility by Digit Sum and Product
class Solution {
    public boolean checkDivisibility(int n) {
        int original = n;
        int sum = 0;
        int product = 1;

        while (n > 0) {
            int digit = n % 10;

            sum += digit;
            product *= digit;

            n /= 10;
        }

        return original % (sum + product) == 0;
    }
}

//Remove Duplicates from Sorted List II
class Solution {
    public ListNode deleteDuplicates(ListNode head) {

        ListNode dummy = new ListNode(0);
        dummy.next = head;

        ListNode prev = dummy;
        ListNode curr = head;

        while (curr != null) {

            // Duplicate found
            if (curr.next != null && curr.val == curr.next.val) {

                int value = curr.val;

                // Skip all nodes with the same value
                while (curr != null && curr.val == value) {
                    curr = curr.next;
                }

                prev.next = curr;
            }
            else {
                // Current node is unique
                prev = curr;
                curr = curr.next;
            }
        }

        return dummy.next;
    }
}

//208-08-2026
//longest consecutive sequence 
class Solution {
    public int longestConsecutive(int[] nums) {
        HashSet<Integer> set=new HashSet<>();
        for(int num: nums){
            set.add(num);
        }
        int longest = 0;

        for (int num : set) {

            // Start only if num is the beginning of a sequence
            if (!set.contains(num - 1)) {

                int current = num;
                int count = 1;

                // Keep checking consecutive numbers
                while (set.contains(current + 1)) {
                    current++;
                    count++;
                }

                longest = Math.max(longest, count);
            }
        }

        return longest;
    }
}

//count commas 2
class Solution {
    public long countCommas(long n) {
        long ans = 0;
        long x = 1000;

        while (x <= n) {
            ans += n - x + 1;
            x *= 1000;
        }

        return ans;
    }
}


//happy numbers
class Solution {
    public boolean isHappy(int n) {
        int slow = n;
        int fast = n;

        do {
            slow = sumOfSquares(slow);
            fast = sumOfSquares(sumOfSquares(fast));
        } while (slow != fast);

        return slow == 1;
    }

    private int sumOfSquares(int n) {
        int sum = 0;

        while (n > 0) {
            int digit = n % 10;
            sum += digit * digit;
            n /= 10;
        }

        return sum;
    }
}


//min add of parenthesis to make the String valid
class Solution {
    public int minAddToMakeValid(String s) {
        int openBrackets=0;
        int closedBrackets=0;
        for(int i=0; i<s.length();i++){
            if(s.charAt(i)=='('){
                openBrackets++;
            }
            else{
                if(openBrackets>0){
                    openBrackets--;
                }
                else{
                    closedBrackets++;
                }
            }
        }
        return openBrackets+closedBrackets;
    }
}


//minimum moves to equal array elemnts
class Solution {
    public int minMoves(int[] nums) {
        int min = nums[0];
        long sum = 0;

        for (int num : nums) {
            min = Math.min(min, num);
            sum += num;
        }

        return (int)(sum - (long) nums.length * min);
    }
}

//minimum changes to make a string beautiful
class Solution {
    public int minChanges(String s) {
        int count=0;
        for(int i=0; i<s.length(); i+=2){
            if(s.charAt(i)!=s.charAt(i+1)){
                count++;
            }
        }
        return count;
    }
}

//majority element II
import java.util.*;

class Solution {
    public List<Integer> majorityElement(int[] nums) {
        HashMap<Integer, Integer> map = new HashMap<>();
        List<Integer> ans = new ArrayList<>();

        for (int num : nums) {
            map.put(num, map.getOrDefault(num, 0) + 1);
        }

        for (int key : map.keySet()) {
            if (map.get(key) > nums.length / 3) {
                ans.add(key);
            }
        }

        return ans;
    }
}

//close strings
import java.util.Arrays;

class Solution {
    public boolean closeStrings(String word1, String word2) {
        // Quick exit if lengths don't match
        if (word1.length() != word2.length()) {
            return false;
        }

        int[] freq1 = new int[26];
        int[] freq2 = new int[26];

        // Count occurrences of each character
        for (char c : word1.toCharArray()) {
            freq1[c - 'a']++;
        }
        for (char c : word2.toCharArray()) {
            freq2[c - 'a']++;
        }

        // Check 1: Both words must have the exact same unique characters
        for (int i = 0; i < 26; i++) {
            if ((freq1[i] == 0) != (freq2[i] == 0)) {
                return false;
            }
        }

        // Check 2: Sort both frequency arrays and compare
        Arrays.sort(freq1);
        Arrays.sort(freq2);

        return Arrays.equals(freq1, freq2);
    }
}

//distribute candies
class Solution {
    public int distributeCandies(int[] candyType) {
        
        Set<Integer> candies = new HashSet<>();

        for (int candy : candyType) {
            candies.add(candy);
        }

        int m = candies.size();
        int n = candyType.length / 2;

        return Math.min(m, n);
    }
}

//find pivot index
class Solution {
    public int pivotIndex(int[] nums) {
        int left_sum=0;
        int right_sum=0;
        for(int num: nums){
            right_sum+=num;
        }
        for(int i=0; i<nums.length; i++){
            right_sum-=nums[i];
            if(left_sum==right_sum){
                return i;
            }
            left_sum+=nums[i];
        }
        return -1;
    }
}
