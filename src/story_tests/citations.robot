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

A citation can be edited
    Create New Citation
    Click  id=choose-button
    Click  button >> text=Muokkaa
    Get Title  ==  Muokkaa viite
    Fill Text  id=title  updated title
    Click  button >> text=Tallenna
    Home Page Should Be Open
    Get Text  body  *=  updated title
    Get Text  body  *=  Viite muokattu.

Editing fails with invalid input
    Create New Citation
    Click  id=choose-button
    Click  button >> text=Muokkaa
    Fill Text  id=pages  invalid pages
    Click  button >> text=Tallenna
    Get Text  body  *=  Virheelliset sivunumerot.
    Fill Text  id=pages  12--20
    Click  button >> text=Tallenna
    Home Page Should Be Open
    Get Text  body  *=  Viite muokattu.
    Get Text  body  *=  test title

Editing requires selecting exactly one citation
    Create New Citation
    Create New Citation
    Get Element  input[name="1"]
    Click  input[name="1"]
    Get Element  input[name="2"]
    Click  input[name="2"]
    Click  button >> text=Muokkaa
    Home Page Should Be Open
    Get Text  body  *=  Valitse yksi viite muokattavaksi.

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
