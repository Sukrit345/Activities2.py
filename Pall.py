def pall(r):
	e = len(r) - 1
	s = 0
	while (s<0):
		if(r[s] != r[e]):
			return False
		
		s+= 1
		e-= 1
	return True

r = (1, 2, 3, 3, 2, 1)

if (pall(r)):
	print('Its a pallendrome')

else:
	print('Its not a pallendrome')