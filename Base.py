print("Programing languages Fundamental")

# Palindrome (same even reverse)


# class Solution:
#     def isPalindrome(self, x):
#         char = str(x)
#         rev = char[::-1]
#         if char==rev:
#             return True
#         else:
#             return False

# ob = Solution()
# ob.isPalindrome(-121)


# Total Waviness of Numbers in Range I

# class Solution(object):
#     def totalWaviness(self, num1, num2):
#         i = num1
#         waviness_count = 0
#         while i<=num2:
#             value = str(i)
#             s_i = 0
#             L_i = len(value)-1
#             while s_i <= L_i:
#                 if s_i!=0 and s_i!=L_i:
#                     if (value[s_i]> value[s_i-1] and value[s_i]>value[s_i+1]) or (value[s_i]< value[s_i-1] and value[s_i]<value[s_i+1]):
#                         waviness_count+=1
#                 s_i+=1
#             i+=1
#         print(waviness_count)
# ob = Solution()
# ob.totalWaviness(198, 202)
        