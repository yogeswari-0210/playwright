from playwright.sync_api  import sync_playwright 




def test_get():
    with sync_playwright () as p :
        context = p.request.new_context()
        response = context.get(url="https://gorest.co.in/public/v2/users",headers={"Authorization": " Bearer 5ce52219ad61b213758c9de12de608cae1d298e2746e21329dff62b9d5b9b488"})
        assert response.status == 200
        print(response.json())


