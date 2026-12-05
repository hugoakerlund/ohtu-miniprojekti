*** Settings ***
Resource         resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Citations

*** Variables ***
${ARTICLE_DOI_URL}         https://doi.org/10.1038/nature14236
${INPROCEEDINGS_DOI_URL}   https://doi.org/10.1109/CVPR.2016.90
${BOOK_DOI_URL}            https://doi.org/10.4324/9781003021339


*** Test Cases ***
User Can Fill Article Creation Form With DOI
     Fill With DOI  ${ARTICLE_DOI_URL}
     Get Text  body  *=  article
     Get Text  id=author  *=  Volodymyr Mnih and Koray Kavukcuoglu and David Silver and Andrei A. Rusu and Joel Veness and Marc G. Bellemare and Alex Graves and Martin Riedmiller and Andreas K. Fidjeland and Georg Ostrovski and Stig Petersen and Charles Beattie and Amir Sadik and Ioannis Antonoglou and Helen King and Dharshan Kumaran and Daan Wierstra and Shane Legg and Demis Hassabis
     Get Text  id=title  *=  Human-level control through deep reinforcement learning
     Get Text  id=journal  *=  Nature
     Get Text  id=year  *=  2015
     Get Text  id=volume  *=  518
     Get Text  id=number  *=  7540
     Get Text  id=pages  *=  529--533

User Can Fill Inproceedings Creation Form With DOI
     Fill With DOI  ${INPROCEEDINGS_DOI_URL}
     Get Text  body  *=  inproceedings
     Get Text  id=author  *=  Kaiming He and Xiangyu Zhang and Shaoqing Ren and Jian Sun
     Get Text  id=title  *=  Deep Residual Learning for Image Recognition
     Get Text  id=booktitle  *=  2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)
     Get Text  id=year  *=  2016
     Get Text  id=editor  *=  Kaiming He and Xiangyu Zhang and Shaoqing Ren and Jian Sun
     Get Text  id=pages  *=  770--778
     Get Text  id=publisher  *=  IEEE

User Can Fill Book Creation Form With DOI
     Fill With DOI  ${BOOK_DOI_URL}
     Get Text  body  *=  book
     Get Text  id=author  *=  Reinette Biggs and Rika Preiser and Alta de Vos and Maja Schlüter and Kristine Maciejewski and Hayley Clements
     Get Text  id=editor  *=  Reinette Biggs and Rika Preiser and Alta de Vos and Maja Schlüter and Kristine Maciejewski and Hayley Clements
     Get Text  id=title  *=  The Routledge Handbook of Research Methods for Social-Ecological Systems
     Get Text  id=publisher  *=  Routledge
     Get Text  id=year  *=  2021

User Can Create A Citation With DOI
     Fill With DOI  ${ARTICLE_DOI_URL}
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
