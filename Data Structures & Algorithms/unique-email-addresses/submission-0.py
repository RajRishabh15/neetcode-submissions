class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        seen=set()
        for email in emails:
            a,b=email.split('@')
            a=a.split('+')[0]
            a=a.replace('.','')
            seen.add(a + '@' + b)
        return len(seen)