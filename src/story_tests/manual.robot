*** Settings ***
Resource         resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Citations


*** Test Cases ***
Creating a manual with correct fields succeeds
    Create Manual
    Creation Should Succeed
    Home Page Should Be Open

A Manual Cannot Be Created Without Required Fields
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  manual
    Set Title  test title
    Set Author  test author
    Click  button >> text=Luo viite
    Create Citation Page Should Be Open
    Get Text  body  *=  manual

Creating a manual fails with incorrect fields
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  manual
    Set Title  test title
    Set Author  test author
    Set Year  2099
    Click  button >> text=Luo viite
    Creation Should Fail With Message  Virheellinen julkaisuvuosi.
    Get Text  body  *=  manual

*** Keywords ***
Create Manual
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  manual
    Set Title  test title
    Set Author  test author
    Set Year  1900
    Click  button >> text=Luo Viite
