*** Settings ***
Resource         resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Citations

*** Variables ***
${DOI_URL}                      https://doi.org/10.1038/nature14236


*** Test Cases ***
User Can Fill Citation Creation Form With DOI
     Fill With DOI  ${DOI_URL}
     Get Text  body  *=  article
     Get Text  id=author  *=  Volodymyr Mnih and Koray Kavukcuoglu and David Silver and Andrei A. Rusu and Joel Veness and Marc G. Bellemare and Alex Graves and Martin Riedmiller and Andreas K. Fidjeland and Georg Ostrovski and Stig Petersen and Charles Beattie and Amir Sadik and Ioannis Antonoglou and Helen King and Dharshan Kumaran and Daan Wierstra and Shane Legg and Demis Hassabis
     Get Text  id=title  *=  Human-level control through deep reinforcement learning
     Get Text  id=journal  *=  Nature
     Get Text  id=year  *=  2015
     Get Text  id=volume  *=  518
     Get Text  id=number  *=  7540
     Get Text  id=pages  *=  529--533

User Can Create A Citation With DOI
     Fill With DOI  ${DOI_URL}
     Click  button >> text=Luo viite
     Creation Should Succeed
     Home Page Should Be Open

*** Keywords ***
Fill With DOI
    [Arguments]  ${doi}
    Go To  ${NEW_CITATION_URL}
    Create Citation Page Should Be Open
    Set DOI  ${doi}
    Click  button >> text=Täytä DOI-tunnisteella

Set DOI
    [Arguments]  ${doi}
    Fill Text  id=doi-input  ${doi}
