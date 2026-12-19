import pytest
from analytics import load, profile, run_tool

def test_profile():
    df=load('sample.csv', b'region,sales\nNorth,10\nSouth,20\nNorth,10\n')
    result=profile(df)
    assert result['rows']==3
    assert result['duplicates']==1

def test_group():
    df=load('sample.csv', b'region,sales\nNorth,10\nSouth,20\nNorth,10\n')
    result=run_tool(df, {'operation':'group','column':'sales','group':'region','aggregation':'sum'})
    assert sum(row['value'] for row in result['records'])==40

def test_unsupported():
    with pytest.raises(ValueError):
        load('sample.exe', b'bad')
