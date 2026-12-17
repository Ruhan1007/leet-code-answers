class Solution:
    def replaceWords(self, dictionary, sentence):
        roots=set(dictionary)
        res=[]
        for word in sentence.split():
            root=word
            for i in range(1,len(word)+1):
                if word[:i] in roots:
                    root=word[:i]
                    break
            res.append(root)
        return " ".join(res)
