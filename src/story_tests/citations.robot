*** Settings ***
Resource         resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Citations

*** Variables ***

*** Test Cases ***
At start there are no citations
    Go To  ${HOME_URL}
    Home Page Should Be Open
    Get Text  body  *=  Järjestelmässä on tällä hetkellä viitteitä 0 kpl.

User can choose a citation type
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  article
    Get Text  body  *=  Lehti:
    Select Options By  id=entry-type  label  inproceedings
    Get Text  body  *=  Konferenssijulkaisu:

When a citation exists deleting a citation succeeds
    Handle Future Dialogs  action=accept
    Create New Citation
    Click  id=choose-button
    Click  button >> text=Poista
    Get Text  body  *=  Järjestelmässä on tällä hetkellä viitteitä 0 kpl.

When a citation exists exporting it to BibTex succeeds
    New Context  acceptDownloads=True
    New Page  ${HOME_URL}
    Handle Future Dialogs  action=accept
    Create New Citation
    Click  id=choose-button
    ${download_promise}=  Promise To Wait For Download
    ...  saveAs=${DOWNLOAD_OUTPUT_DIR}/citations.bib
    Click  button >> text=Ulosta
    ${download}=  Wait For  ${download_promise}
    File Should Exist  ${download}[saveAs]

When creating a citation fails form input values stay unchanged
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  article
    Set Title  test title
    Set Author  test author
    Set Journal  test journal
    Set Year  1900
    Set Pages  abc
    Click  button >> text=Luo viite
    Creation Should Fail With Message  Virheelliset sivunumerot.
    Get Text  id=author  *=  test author
    Get Text  id=journal  *=  test journal
    Get Text  id=year  *=  1900
    Get Text  id=pages  *=  abc

*** Keywords ***
Create New Citation
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  article
    Set Title  test title
    Set Author  test author
    Set Journal  test journal
    Set Year  1900
    Click  button >> text=Luo viite
