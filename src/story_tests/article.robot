*** Settings ***
Resource         resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Citations


*** Test Cases ***
Creating an article with correct fields succeeds
    Create Article
    Creation Should Succeed
    Home Page Should Be Open

An article cannot be created without required fields
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  article
    Set Title  test title
    Set Journal  test journal
    Set Pages  12-100
    Click  button >> text=Luo viite
    Create Citation Page Should Be Open
    Get Text  body  *=  article

Creating an article fails with incorrect fields
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  article
    Set Title  test title
    Set Author  test author
    Set Journal  test journal
    Set Year  1900
    Set Pages  12-0
    Click  button >> text=Luo viite
    Creation Should Fail With Message  Virheelliset sivunumerot.
    Get Text  body  *=  article


*** Keywords ***
Create Article
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  article
    Set Title  test title
    Set Author  test author
    Set Journal  test journal
    Set Year  1900
    Click  button >> text=Luo viite
