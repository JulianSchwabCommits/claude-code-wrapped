import json,os
W=os.environ.get('CW_WORK','work'); H=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(W+'/stats.json'))
open('claude-wrapped.html','w').write(open(H+'/template.html').read().replace('/*DATA*/null',json.dumps(d)))
print('wrote claude-wrapped.html')
