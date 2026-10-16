from hindsight.features.structural import common_neighbors, jaccard, adamic_adar
def test_cn():
    adj={1:{2,3},2:{1,3},3:{1,2}}
    assert common_neighbors(adj,1,2)==1
    assert jaccard(adj,1,2)==1/3
    assert adamic_adar(adj,1,2)>0

