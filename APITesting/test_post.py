from playwright.sync_api import sync_playwright



def test_post():
    with sync_playwright () as p :
        data = {"id":8435788,"name":"yogi",
                "email":"yogi@gmail.com",
                "gender":"female",
                "status":"inactive"}
        context = p.request.new_context()
        response = context.post(url="https://gorest.co.in/public/v2/users",
                                headers={"Authorization": " Bearer 5ce52219ad61b213758c9de12de608cae1d298e2746e21329dff62b9d5b9b488",
                                         "content-type":"application/json",},data=data)
        assert response.status ==  201 or 200
        print(response.json())