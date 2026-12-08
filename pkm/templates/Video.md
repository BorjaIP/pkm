<%*
  let title = tp.file.title
  if (title.startsWith("Untitled")) {
    title = await tp.system.prompt("Title");
    await tp.file.rename(title);
  } 
  const types = ["talk", "conference", "tutorial", "interview", "demo", "podcast"];
  const type = await tp.system.suggester(types, types, false, "Type of video");
  tR += "---"
%>
title:  <%* tR += title %>
created: <% tp.date.now("dddd Do MMMM YYYY HH:mm") %>
aliases: 
tags: 
  - video
---
- Type: <%* tR += (type || "talk") %>
- Source: 
- Speaker: 
- Duration: 

---

# TL;DR

# Summary

# Chapters

**0:00 — ** 
**0:00 — ** 
**0:00 — ** 

# Key takeaways

1. 

# Quotes

- 

# Caveats

- 

# Related

- 
