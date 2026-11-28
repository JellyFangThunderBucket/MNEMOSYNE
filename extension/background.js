chrome.action.onClicked.addListener(async tab => {
  const url = chrome.runtime.getURL('archive.html');
  const existing = (await chrome.tabs.query({})).find(t => t.url?.startsWith(url));
  if (existing) { await chrome.tabs.update(existing.id,{active:true}); await chrome.windows.update(existing.windowId,{focused:true}); }
  else await chrome.tabs.create({url: url + (tab.url?.startsWith('https://chatgpt.com/') ? '?tab='+tab.id : '')});
});
