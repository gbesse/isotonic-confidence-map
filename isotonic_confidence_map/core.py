import bisect,math
from .common import number,integer,unique_ids

def run(data):
 calibration=data['calibration'];evaluation=data.get('evaluation',[]);unique_ids(calibration);unique_ids(evaluation)
 if not 1<=len(calibration)<=5000 or len(evaluation)>5000 or{x['id']for x in calibration}&{x['id']for x in evaluation}:raise ValueError('split')
 for row in calibration+evaluation:number(row['score'],0,1);integer(row['label'],0,1);number(row.get('weight',1),1e-9,1e9)
 grouped={}
 for row in calibration:
  x=row['score'];weight=row.get('weight',1);W,Y=grouped.get(x,(0,0));grouped[x]=(W+weight,Y+weight*row['label'])
 xs=sorted(grouped);blocks=[]
 for i,x in enumerate(xs):
  w,y=grouped[x];blocks.append({'first':i,'last':i,'weight':w,'weighted_labels':y})
  while len(blocks)>1 and blocks[-2]['weighted_labels']/blocks[-2]['weight']>blocks[-1]['weighted_labels']/blocks[-1]['weight']:
   b=blocks.pop();a=blocks.pop();blocks.append({'first':a['first'],'last':b['last'],'weight':a['weight']+b['weight'],'weighted_labels':a['weighted_labels']+b['weighted_labels']})
 fitted=[0]*len(xs)
 for block in blocks:
  for i in range(block['first'],block['last']+1):fitted[i]=block['weighted_labels']/block['weight']
 def transform(x):return fitted[max(0,bisect.bisect_right(xs,x)-1)]
 outputs=[{'id':r['id'],'original_score':r['score'],'calibrated_probability':transform(r['score'])}for r in evaluation];weight=math.fsum(r.get('weight',1)for r in evaluation)
 before=math.fsum(r.get('weight',1)*(r['score']-r['label'])**2 for r in evaluation)/weight if weight else None;after=math.fsum(r.get('weight',1)*(o['calibrated_probability']-r['label'])**2 for r,o in zip(evaluation,outputs))/weight if weight else None
 outside = {'below_calibration':0,'above_calibration':0}
 for row in evaluation:
  outside['below_calibration'] += row['score'] < xs[0]
  outside['above_calibration'] += row['score'] > xs[-1]
 return {'outside_calibration_counts':outside,'fitted_scores':[{'score':x,'probability':p}for x,p in zip(xs,fitted)],'evaluation':outputs,'heldout_weighted_brier_before':before,'heldout_weighted_brier_after':after,'transform_policy':'right_continuous_step_between_calibration_scores_clamped_at_endpoints','model':'weighted_pool_adjacent_violators_fit_only_on_calibration_no_quality_guarantee'}
