function promptPooki() {
  ensimmainen = confirm('Oletko varma?');
  if (ensimmainen) {
    toinen = confirm('Oletko aivan varma?');
    if (toinen) {
      return confirm('OLETKO AIVAN VARMA!!?\nSKARPPAA SENKIN POOKI!');
    }
  }
  return false;
}

function hideButtons(buttons) {
  for (let i = 0; i < buttons.length; ++i) {
    buttons[i].style.visibility = "hidden";
  }
}

function showButtons(buttons) {
  for (let i = 0; i < buttons.length; ++i) {
    buttons[i].style.visibility = "visible";
  }
}

function updateButtons()  {
  let checkedBoxes = document.getElementsByClassName("checkbox");
  let buttons = document.getElementsByClassName("button");
  for (let i = 0; i < checkedBoxes.length; ++i) {
    if (checkedBoxes[i].checked) {
      showButtons(buttons);
      return;
    }
    else {
      hideButtons(buttons);
    }
  }
}
