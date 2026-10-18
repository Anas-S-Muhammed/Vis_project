from hindsight.features.structural import adamic_adar, common_neighbors, jaccard


def test_cn():
    adj={1:{2,3},2:{1,3},3:{1,2}}
    assert common_neighbors(adj,1,2)==1
    assert jaccard(adj,1,2)==1/3
    assert adamic_adar(adj,1,2)>0

