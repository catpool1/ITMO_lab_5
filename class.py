import re

# res = re.search('meow', 'dfgnmeowhcvgfvfcvcvfgg!')
# print(dir(res))
# print(res.end())
# print(res.start())
# print(res.re)
# print(res.string)

# res = re.search('me(ow)', 'dfgnmeowhcvgfvfcvcvfgg!')
# print(res.group(1))

# res = re.findall('meow', 'dfnjfmeowdfjgnjidfnmeowgkn!!!')
# print(res)

# res = re.match('meow', 'meowdjfgjidmeowsdjfn')
# print(res)

# res = re.finditer('meow', 'sdnfmeowfkngmeow')
# print(res)
# print(next(res))
# print(next(res))


# res = re.split('meow', 'jsnfdfmeowdfjgnmeow')
# print(res)
# res = re.sub('meow', 'bark', 'sijngfdmeow')
# print(res)

# res = re.search(r'meow\\n', 'fdjgndfjimeow\\njifn')
# print(res)


# res = re.findall(r'm.ow', 'fjdgndimeowdfkgfdmeowdf m ow m!ow mow')
# print(res)


# res = re.findall(r'm[e *]ow', 'fjdgndimeowdfkgfdmeowdf m ow m!ow mow')
# print(res)

# res = re.findall(r'm[aA-zZ]ow', 'fjdgndimeowdfkgfdmaowdf m ow m!ow mow mSow')
# print(res)

# res = re.findall(r'm[aA-zZ1-3]ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow mSow')
# print(res)

# res = re.findall(r'm[^aA-zZ1-3]ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow mSow')
# print(res)

# res = re.findall(r'm\dow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow mSow')
# print(res)

# res = re.findall(r'm\Dow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow mSow')
# print(res)

# res = re.findall(r'm\wow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow mSow m_ow')
# print(res)

# res = re.findall(r'm\Wow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow mSow m_ow')
# print(res)

# res = re.findall(r'm\sow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow mSow m_ow')
# print(res)

# res = re.findall(r'\bm.ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow mSow m_ow')
# print(res)

# res = re.findall(r'me*ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow meeeeeeeow meeow')
# print(res)

# res = re.findall(r'me+ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow meeeeeeeow meeow')
# print(res)

# res = re.findall(r'me?ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow meeeeeeeow meeow')
# print(res)

# res = re.findall(r'me{2,7}ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow meeeeeeeow meeow')
# print(res)

# res = re.findall(r'm[e?]{2,7}ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow meeeeeeeow mee?ow')
# print(res)

# res = re.findall(r'm.*ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow meeeeeeeow meeow')
# print(res)

# res = re.findall(r'm.*?ow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow meeeeeeeow meeow')
# print(res)

# res = re.findall(r'eow|Meow|Deow', 'fjdgndimeowdfkgfdm2owdf m ow m!ow mow meeeeeeeow Deow')
# print(res)




# res = re.findall(r'(?:m.*?ow)+', 'jinjimeowmeeeeeeeowsdffm owmmmowm2owubc')
# print(res)

# res = re.findall(r'name:([A-Z][a-z]+) ', 'name:Masha Age19 year:2001')
# print(res)

# res = re.sub(r'(\w+).(\w+)', r'\2-\1 \1', 'lala.haha')
# print(res)



# res = re.findall(r'(?=.*\d)(?=.*[A-Z])\S+', 'passWord8')
# print(res)


# my_re = re.compile(r'm.ow')
# res = re.findall(my_re, 'ijsdnvjinsdmeowsdjivnsdjmeow')
# print(res)
# res = re.findall(my_re, 'ijsdnvjmowinsdmeowsdjivnsdjmeow')
# print(res)
# res = re.findall(my_re, 'ijsdnvjim-ownsdmeowsdjivnsdjmeow')
# print(res)


# res = re.findall('Me*ow', 'dfndjifMeowmeow', flags=re.IGNORECASE)
# print(res)

# res = re.findall('^Me*ow', """dfndjifMeowmeow
# Meeowsdkf
# Meowsjdfnj""", flags=re.MULTILINE)
# print(res)