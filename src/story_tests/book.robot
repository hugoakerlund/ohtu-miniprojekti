*** Settings ***
Resource         resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Citations


*** Test Cases ***
Creating a book with correct fields succeeds
    Create Book
    Creation Should Succeed
    Home Page Should Be Open

A book cannot be created without required fields
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  book
    Set Title  test title
    Set Pages  12-100
    Click  button >> text=Luo viite
    Create Citation Page Should Be Open
    Get Text  body  *=  book

Creating a book fails with incorrect fields
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  book
    Set Title  test title
    Set Author  test author
    Set Editor  test editor
    Set Publisher  test publisher
    Set Year  1900
    Set Volume  abc
    Click  button >> text=Luo viite
    Creation Should Fail With Message  Vuosikerran on oltava numeerinen.
    Get Text  body  *=  book


*** Keywords ***
Create Book
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  book
    Set Title  test title
    Set Author  test author
    Set Editor  test editor
    Set Publisher  test publisher
    Set Year  1900
    Click  button >> text=Luo viite
