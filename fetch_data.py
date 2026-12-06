"""Fetch original study CSV and verify/regenerate the minimal analysis data."""
from pathlib import Path
import hashlib
import urllib.request
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
DATA.mkdir(exist_ok=True)
SOURCE = DATA / 'responses_0425_features.csv'
URL = ('https://raw.githubusercontent.com/petezh/ChatGPT-Advice/main/'
       'data/cleaned_responses/responses_0425_features.csv')
EXPECTED = 'ec37e492992575f3d793ee5c8829f5d696e621dc'
if not SOURCE.exists():
    urllib.request.urlretrieve(URL, SOURCE)
raw = SOURCE.read_bytes()
sha = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
if sha != EXPECTED:
    raise ValueError(f'Source changed (Git blob {sha}); inspect before proceeding.')
df = pd.read_csv(SOURCE, dtype={'participant_id': str})
assert len(df) == 2828 and df.participant_id.nunique() == 118
assert df[['topic','participant_id','advice_is_correct','weight_on_advice']].notna().all().all()
assert set(df.advice_is_correct) == {0, 1}
assert (df.weight_on_advice >= 0).all()
ids = {v: i+1 for i,v in enumerate(sorted(df.participant_id.unique()))}
result = pd.DataFrame({'participant':df.participant_id.map(ids), 'topic':df.topic,
    'advice_is_correct':df.advice_is_correct.astype(int),
    'moved_toward_advice':(df.weight_on_advice > 0).astype(int)})
result = result.sort_values('participant',kind='stable').reset_index(drop=True)
out = DATA / 'analysis_data.csv'
if out.exists():
    pd.testing.assert_frame_equal(pd.read_csv(out), result)
    print('Existing analysis CSV matches all 2,828 projected source records.')
else:
    result.to_csv(out,index=False)
    print('Wrote', out)
print('Original data:', SOURCE)
