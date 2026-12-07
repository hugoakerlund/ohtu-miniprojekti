*** Settings ***
Resource         resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Citations


*** Test Cases ***
Creating misc with correct fields succeeds
    Create Misc
    Creation Should Succeed
    Home Page Should Be Open

Misc cannot be created without required fields
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  misc
    Set Title  test title
    Set Author  test author
    Click  button >> text=Luo viite
    Create Citation Page Should Be Open
    Get Text  body  *=  misc

Creating misc fails with incorrect fields
    Go To  ${NEW_CITATION_URL} 
    Create Citaion Page Should Be Open
    Select Options By  id=entry-type  label  misc
    Set Title  test title
    Set Year  4444
    Set Author  test author
    Click  button >> text=Luo viite
    Creation Should Fail With Message  Virheellinen julkaisuvuosi.
    Get Text  body  *=  misc

*** Keywords ***
Create Misc
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  misc
    Set Title  test title
    Set Year  1900
    Set Author  test author
    Click  button >> text=Luo viite
