*** Settings ***
Resource         resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Citations

*** Test Cases ***
A reader can see each citation's tags on the home page
    Add A Citation About Research
    Open The Home Page
    The Page Shows The Research Tag

A reader can see all tags and choose one to find related citations
    Add A Citation About Research
    Open The Search Page
    The Page Shows The Research Tag
    Choose The Research Tag
    The Results Include The Research Citation

A reader can find citations by searching for a tag
    Add A Citation About Research
    Search For The Research Tag
    The Results Include The Research Citation

A reader can add a tag while adding a citation
    Add A Citation About Research
    Open The Home Page
    The Page Shows The Research Tag

A reader can change and remove a citation's tags
    Add A Citation About Research
    Open The Research Citation For Editing
    Replace Its Tag With Writing
    Save The Citation
    The Page Shows The Writing Tag
    Open The Research Citation For Editing
    Remove Its Tag
    Save The Citation
    The Page Does Not Show The Writing Tag

*** Keywords ***
Add A Citation About Research
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Select Options By  id=entry-type  label  article
    Set Title  test title
    Set Author  test author
    Set Journal  test journal
    Set Year  1900
    Fill Text  id=tags  research
    Click  button >> text=Luo viite

Open The Home Page
    Go To  ${HOME_URL}

Open The Search Page
    Go To  ${HOME_URL}/search

The Page Shows The Research Tag
    Get Text  body  *=  research

Choose The Research Tag
    Click  text=research

Search For The Research Tag
    Go To  ${HOME_URL}/search?query=research

The Results Include The Research Citation
    Get Text  body  *=  test title

Open The Research Citation For Editing
    Click  id=choose-button
    Click  button >> text=Muokkaa

Replace Its Tag With Writing
    Fill Text  id=tags  writing

Save The Citation
    Click  button >> text=Tallenna

The Page Shows The Writing Tag
    Get Text  body  *=  writing

Remove Its Tag
    Fill Text  id=tags  ${EMPTY}

The Page Does Not Show The Writing Tag
    Get Text  body  not contains  writing
