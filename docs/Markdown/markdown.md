---
title: "Markdown - My Go-to Markup Tool"
date: 2023-10-18
---

# Markdown - My Go-to Markup Tool

!!! info ""

    Markdown is easy to use, fun, and applied by many technology professionals. If you don't know it, it only takes minutes to learn!   
    **Mark my words**.

## Introduction

Markdown is a super-lightweight markup language. It makes plaintext become *more*. Markdown uses plaintext characters to create formatted text. It's been around since 2004 and I honestly don't think I could live without it. Markdown is an extremely important part of my toolkit.

I use it as the basis for lab documentation (in VS Code and JupyterLab), within my note-taking program (Joplin), and on this very website. You'll find it as a built-in feature on websites such as Reddit and StackExchange. It also exists in community-based platforms such as Slack and Discord. You can also enable a limited version of it in some Google apps. Plugins exist for most blogging platforms and many other frameworks and applications support it in one way or another.

Here's an example of some Markdown and the corresponding displayed text.

### Markdown Example

```
## The Red Dog

**The red dog could not be seen by other dogs**

*That is an oversimplification*

- Dogs don't see red as we do
- Instead, a red dog would appear to the other dog as faded brown or gray.

> Note: there are a very limited amount of red dogs on planet earth.
```

### Displayed Text

## The Red Dog

**The red dog could not be seen by other dogs**

*That is an oversimplification*

- Dogs don't see red as we do
- Instead, a red dog would appear to the other dog as faded brown or gray.

> Note: there are a very limited amount of red dogs on planet earth.

!!! info ""

    😀 Nice huh? You might even be using Markdown without knowing it—or some derivative of Markdown. Check out the video below to see some examples of how and where I use Markdown.

## Video

Check out this video of how I use Markdown in VS Code, Joplin, and JupyterLab! Read on for more information about Markdown.

<div class="video-lab-wrapper">
  <div class="video-lab-toolbar">
    <button type="button" class="video-popout-btn">Pop out video</button>
  </div>
  <div class="video-frame-slot">
<iframe
  src="https://www.youtube-nocookie.com/embed/3g_42d_HRgk?start=564"
  title="Markdown - my Go-To Markup Tool - for Mildly Metamorphic Text Transformation..."
  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
></iframe>
</div>
</div>

## Markdown Basic Usage

<table>
  <thead class="thead-light"><tr><th>OPTION</th><th>MARKDOWN</th></tr></thead>
  <tbody>
    <tr><td>Heading</td><td><pre># H1<br>## H2<br></pre></td></tr>
    <tr><td>Bold</td><td><pre>**bold text**</pre></td></tr>
    <tr><td>Italic</td><td><pre>*italicized text*</pre></td></tr>
    <tr><td>Blockquote</td><td><pre>&gt; blockquote</pre></td></tr>
    <tr><td>Ordered List</td><td><pre>1. First item<br>2. Second item<br>3. Third item<br></pre></td></tr>
    <tr><td>Unordered List</td><td><pre>- First item<br>- Second item<br>- Third item<br></pre></td></tr>
    <tr><td>Code</td><td><pre>`enter_code_here`</pre></td></tr>
    <tr><td>Horizontal Rule</td><td><pre>---</pre></td></tr>
    <tr><td>Link</td><td><pre>[title](https://davescli.com)</pre></td></tr>
    <tr><td>Image</td><td><pre>![image_text](path_to_image)</pre></td></tr>
</tbody>
</table>

!!! success ""

    🗒️ ****Notes****:  
    ◘ Headings can generally be up to 6 levels deep with the fifth or sixth level looking essentially the same as bolded text (depending on the platform).   
    ◘ You can also use underscores (_) instead of asterisks (*) for italics and bold options.   
    ◘ Horizontal rules and other elements may look different depending on the CSS styling that is used. For example, on this website, the horizontal rule looks like three asterisks.

## Code Block Example

Code blocks are super important for what I do. However, not all platforms support code blocks because they inhabit multiple lines. Here is an example of a code block with Markdown:

````
```python
import os
cwd = os.getcwd()
print("current working directory":", cwd)
```
````

After being marked up and displayed, the code might look like this:

```python
import os
cwd = os.getcwd()
print("current working directory":", cwd)
```

Exactly how it is displayed will depend on the CSS being used and the platform in question. It also depends on whether you placed a programming language name after the triple backtick. For example, if we were to remove "python" from that, then it would remove some CSS styling, and it might look more plain, such as this:

```
import os
cwd = os.getcwd()
print("current working directory":", cwd)
```

At least, that's how it looks on this website. Other websites and platforms will differ!

## VS Code Example

I mentioned that I write most of my lab documents using Markdown. Here's an example of Markdown being used in VS Code.

![](../assets/images/pages/markdown-vscode-1-1-1.png)

On the left side, I have written the document in Markdown. On the right, you can see the "preview" version of it in VS Code. While Markdown preview works by default in VS Code, I am using the Markdown Preview Github Styling extension. It makes the preview look just like it would on Github.com.

!!! info ""

    📽️ In case you are wondering, "Lab 40" is the final lab of the upcoming **Linux Networking - Basics and Beyond** video course.

---

👨🏻‍💻 **TECH TIP**: If you need to put a bunch of notes and identifying information at the beginning of a Markdown document, but don't want it to show up in preview mode, use the following syntax:

```
---
Title: test_title
ID: <ID_number>
Meta-data: <enter metadata here>
etc...
---
```

You can also use this format with YAML data to create a preamble table (that *is* displayed).

---

## Not all Markdowns are Created Equal!

The original Markdown converter (written by John Gruber) was written in an ambiguous way. It allowed other entities to adopt it and implement it the way they wanted. This makes for differences from one Markdown environment to another. For example, code snippets might be available, but code blocks might not.

Enter CommonMark. This is a strongly defined, highly compatible specification for Markdown. This is the version of Markdown used most often—by the likes of GitHub and GitLab, Reddit, and Stack Exchange. If you are working with Markdown, chances are that you are working with CommonMark. All of the options in the previous table are available in CommonMark.

## More Markdown formatting I use

- em dash (—):
  - `&mdash;`
- en dash (–):
  - `&ndash;`
- deleted text (~~delete~~):
  - `~~delete~~`
- Hidden text (on Discord)
  - `||hidden text||`
- Prevent link embeds on Discord < >:
  - `[link_name](<https://davescli.com>)`
- Collapsible Code:
  - Use the `<details>` and `<summary>` tags.
  - For example:

### Markdown:

```
<details>
  <summary>Click to expand!</summary>
  
  ## Heading 1
  1. list 1
  2. list 2
     * bullet 1
     * bullet 2

</details>
```

### Displayed Text:

Click to expand!

## Heading 1

1. list 1
2. list 2
   - bullet 1
   - bullet 2

!!! success ""

    🤔 Sometimes Markdown doesn't have the features you might require. So HTML is usually the helper (if your platform supports it).   
    For example, superscript, subscript, tables, colored text, and other elements. Use Markdown and HTML together for optimal viewing pleasure!

## Markdown Readers:

- Glow: <https://github.com/charmbracelet/glow>
- mdless: <https://github.com/ttscoff/mdless>
- Lynx
- Grip (runs a webserver)
- Vim + GoYo plugin
- VSCode has "Preview Mode"
- Joplin

## Summary

Markdown is a lightweight markup language used to take plain text and format it to incorporate bold, italics, headings, lists, images, links, and especially, code. It's incredibly easy to learn and to use. Consider adding it to your toolkit today. It can make your workflow more efficient.

!!! success ""

    💡 For more information, see the following links:  
    - [Wikipedia](https://en.wikipedia.org/wiki/Markdown)- [Markdown Guide Cheat Sheet](https://www.markdownguide.org/cheat-sheet/)  
    - [CommonMark](https://commonmark.org/)

!!! abstract ""

    👍 I hope you liked this article! Until next time!

---
