---
title: "VS Code Integrated Terminal"
description: "The Integrated terminal in VS Code can be your one and only terminal - if you wish it!"
date: 2025-02-05
---

# VS Code Integrated Terminal

The VS Code integrated terminal can be used to enter commands, access files and directories, and create and open files to be programmed in the editor window. This post shows how to work with and configure the integrated terminal.

!!! tip ""

    💻 In this post, I am working on a Linux system (what else is new?)   
    However, the integrated terminal will function in essentially the same way on Windows and macOS.

!!! warning ""

    💡 If you are new to VS Code I recommend starting with my [**VS Code Basics**](vs-code-basics.md) article.

---

## Basic Usage

To open the terminal (or unhide it) simply press `` Ctrl + ` ``. (That's the backtick symbol.) Once opened, you can work with it like any other terminal. Issue commands as you normally would and run code from your editor window at will. See the figure below for an example.

![](../assets/ghost/images/2023/11/vscode-with-terminal.png)

*Figure 1 - Integrated Terminal in VS Code*

!!! info ""

    🐟 I actually have four terminals open here and am currently working in the shell called "fish" (it's my favorite). However, I also have a bash shell, powershell (called pwsh), and a root shell, all running in separate terminals - behind the scenes.

You can adjust the size of the terminal window by clicking and dragging on the border of the window. The integrated terminal is displayed in the same window area as: Problems, Output, Debug Console, and Ports.

!!! success ""

    💡 In the figure above I am writing a lab for an upcoming course. There are two editor windows: one with a markdown file (on the right), and one showing that markdown file in preview mode. In this scenario, I use the terminal to test commands that need to be issued in the lab.

To hide the terminal window, once again press `` Ctrl + ` `` . That is the toggle for the integrated terminal. Once you do, your working area will automatically become the code editor window.

To actually close a terminal, type `exit` or press `Ctrl + d` as you normally would with any other terminal. If need be, you could assign a custom keyboard shortcut to "terminate the terminal". It's `workbench.action.terminal.kill`.

!!! info ""

    😁 But I rarely kill the terminal because... "you know I can't live without my terminal!" (And vice-versa...)

There you go—the terminal is easy to use. Let's discuss more about how you can use it in VS Code.

## Creating Additional Terminals

You might need additional terminals for a variety of reasons: quick access to different directories; access to different shells; automating terminal actions; and so forth. No problem. To make a new terminal do one of the following:

- Press `` Ctrl + Shift+ ` `` on the keyboard.
- Go to: Menu bar > Terminal > New Terminal.
- Click the `+` sign above the list of working terminals. (This will build a terminal from your default profile.)
- Click the down arrow next to the `+` sign to launch a profile. (From here you can select the profile for the terminal to use.)

![](../assets/ghost/images/2023/11/terminals-add.png)

The last option is where you can choose different shells—if you have them installed. As a sysadmin/devops type person, I need access to Bash and PowerShell, plus I use Fish as my main shell. But you may find that you need other shells such as zsh and sh, multiplexers such as tmux, or debuggers such as the JavaScript Debugger Terminal. If you don't have them, they can be added, as we will demonstrate later.

Once you have additional terminals, you can switch between them by pressing the `Ctrl + Pageup` and `Ctrl + Pagedn` shortcuts.

!!! abstract ""

    👍 When the developers of VS Code programmed the integrated terminal (and Bash) to work properly in the Linux version of VS Code (around 2018 or so), it became my main IDE.   
    While I use other IDEs and other terminals, the VS Code integrated terminal can handle a lot of what I throw at it. It is very handy if I am working on a developing project or if I am building labs. I'm constantly using it. It makes VS Code quite indispensable.   
    To quote a good tech friend of mine (when asked about using other IDEs such as Fleet): "You'll have to pry VS Code out of my cold, dead hands!" Pretty graphic, but the sentiment is understood.

<!-- Ghost signup card removed: add a Kit form here if wanted -->

## Splitting the Terminal

Sometimes you want to do some side-by-side work in two terminals. That would require a split.

Splitting a terminal in VS Code is easy. Do one of the following:

- Press `Ctrl + Shift + 5` on the keyboard
- Go to: Menu bar > Terminal > Split Terminal
- Click the Split button next to the terminal list in the terminal panel. (if your terminal list column is wide enough)
- Click the Launch Profile drop-down arrow, go to Split Terminal, and select the shell type you want.

Any one of those will split the current terminal in two.

You can split the terminal as many times as you want, but more than one split might be difficult to work with. Plus, as of the writing of this post, VS Code only allows for one-dimensional splitting—meaning vertically or horizontally—depending on the positioning of your terminal.

![](../assets/ghost/images/2023/11/split-terminal2.png)

*Figure 2 - Split Terminal with a Vertical Split*

As you can see in the figure, the current working terminal is vertically split. The left side is running the "top" program, and the right side is listing the contents of the working directory. A split terminal is displayed in the right pane with a tabbed connector as shown in Figure 2 where it says "split".

You can switch between split terminals by using the `Alt + arrow` keys. In this case I need the left and right arrows. But if you have the entire terminal displayed to the right, and the split is occurring horizontally, then you would need to use the up and down arrows. When used with `Alt` this can make the program think that you want to enable the menu bar in VS Code. That can be annoying, so a custom shortcut could be created like this:

1. Go to Keyboard Shortcuts
   1. File > Preferences > Keyboard Shortcuts
   2. or, use the chord `Ctrl + K` and `Ctrl + s`
2. Type `workbench.action.terminal.focusNextPane`.
3. Click the edit icon and press the keyboard shortcut combination you would like to use.

That can be done for `workbench.action.terminal.focusPreviousPane` as well.

Now you can use your custom shortcuts to navigate between the split terminals. Just make sure that they don't interfere with any other operations within your computer!

## Maximizing the Terminal

You can "maximize" the terminal so that it inhabits the terminal *and* code editor window areas. There are a couple of ways to do this:

- Click the "Maximize Panel Size" button (square or up arrow) above the list of terminals.
- Create a custom shortcut.

The shortcut is my favorite method. I try to stay away from the mouse as much as possible. (Not because of my fear of mice, but because of the perceived gain in efficiency.) As of the writing of this post, to create a keyboard shortcut, you will need to access one of the workbench settings. At some point, I could see the developers of VS Code adding a standard shortcut for this, but for now, one does not exist.

1. Go to Keyboard Shortcuts
   1. File > Preferences > Keyboard Shortcuts
   2. or, use the chord `Ctrl + K` and `Ctrl + s`
2. Type `workbench.action.toggleMaximizedPanel`
3. Click the edit icon and press the keyboard shortcut combination you would like to use.

That should save the shortcut for the current user. Once done, that shortcut will act as a toggle to maximize the panel and restore it back to its original location. Try using it to maximize and restore the terminal. Quite awesome.

!!! info ""

    👽 In the past I used the shortcut **`Ctrl + Shift + Q`** but that is a fairly strange one. I have so many keyboard shortcuts that I am running out of options! Also, it is dangerously close to **`Ctrl + W`** which will close your current editor window. Now I use **`Ctrl + Shift + [`** but that conflicts with folding notebooks. Long story short: Choose wisely!

This feature also works in Zen mode (`Ctrl + K Z`) where it will effectively run the terminal in full screen for additional space. Tmux works well in this mode. (With tmux, you can also split in the second dimension.) See the figure below for an example.

![](../assets/ghost/images/2023/11/zen-tmux.png)

*Figure 3 - Zen Mode in VS Code with tmux split into three terminals.*

!!! warning ""

    🗒️ Remember, to exit Zen mode, either press **`Ctrl + K Z`** again or press **`Esc`** twice while in an editor window.   
    For more about Zen mode see my [**VS Code Basics**](vs-code-basics.md) article.

---

!!! success ""

    ⚙️ There is so much more you can configure for the terminal. Click on the drop down arrow above the terminal list and select ****Configure Terminal Settings****. Now, in the Editor panel you can change from integrated to external, customize what terminal to run in Linux, allow/disallow keyboard chords, and much more.

## Working with Profiles

If you don't have access to the shell that is required, you might need to install the shell to the operating system and create a profile to it. For example, on a Windows system you will have PowerShell by default.

However, I highly recommend running a Bash shell also—a full WSL instance or GitBash for example. (Everyone should be running Bash in one form or another!)

macOS uses the zsh shell by default (as of the writing of this article). On a Linux system, aside from Bash, I recommend Fish or Zsh, as they can help your workflow tremendously.

!!! success ""

    🐟 macOS uses the zsh shell by default (as of the writing of this article).   
    On a Linux system, aside from Bash, I recommend Fish or Zsh, as they can help your workflow tremendously. Once installed, they will integrate with VS Code after a restart.

As mentioned, you can list the profiles available to you by clicking the drop down arrow above the list of currently open terminals. This allows you to select whatever shell you like. Normally, if the shell is installed, VS Code will see it and allow you to easily build a terminal based on it. However, in some cases, you will need to create a new profile. This will require that you can work in JSON.

To create a new profile go to the `settings.json` file.

1. Open the Command Palette (`F1` or `Ctrl + Shift + P`)
2. Type `open user settings JSON` and select the option that says "Preferences: Open User Settings (JSON)".
3. Look for the section that says `"terminal.integrated.profiles.<OS_type>"`

You can add your own profiles if you wish.

For example, PowerShell in Windows:

```json
 "terminal.integrated.profiles.windows": {
    "PowerShell -NoProfile": {
      "source": "PowerShell",
      "args": ["-NoProfile"]
    }
  }
```

Or, to add zsh in Linux:

```json
"terminal.integrated.profiles.linux": {
    "zsh (login)": {
      "path": "zsh",
      "args": ["-l"]
    }
  }
```

You can add other attributes such as "icon" and "color" to modify the look of the icon. For example:

```json
"icon": "terminal-bash",
"color": "terminal.ansiRed"
```

!!! warning ""

    🗒️ Watch your commas when working in JSON!

Here's an example of integrated profiles in settings.json on one of my Linux systems:

```json
"terminal.integrated.profiles.linux": {
        "bash": {
            "path": "bash",
            "icon": "terminal-bash",  
            "color": "terminal.ansiYellow"          
        },
        "bash-root": {
            "path": "bash",
            "icon": "terminal-bash",            
            "color": "terminal.ansiRed"            
        },
        "zsh": {
            "path": "zsh",
            "icon": "zap",
            "color": "terminal.ansiCyan"
        },
        "fish": {
            "path": "fish",
            "icon": "light-bulb"
            
        },
        "tmux": {
            "path": "tmux",
            "icon": "terminal-tmux"
        },
        "pwsh": {
            "path": "pwsh",
            "icon": "terminal-powershell",
            "color": "terminal.ansiBlue"
        }        
    },
```

If you need to change your default profile, you can do it in Settings, or here in settings.json by modifying the following:

`"terminal.integrated.defaultProfile.linux": "fish",`

Set it to whatever profile you wish, and any terminal that is created will default to that profile and shell.

As we mentioned, newly installed shells will usually be available to you automatically in VS Code. However, this is the place to go if you want to configure how those shells operate and how they are presented by VS Code. Excellent ^

!!! tip ""

    🗝️ This article is all about the **integrated** terminal. However, in some cases, you may want to run an **external** terminal that initiates from VS Code.   
    To do so, press **`Ctrl + Shift + C`**. Note that this only works if the current terminal is hidden. When you do so, VS Code will signal the operating system to open the default terminal outside of VS Code. However, it places you in the current VS Code working directory.

## Terminal Fonts

Let's get a little more nerdy. You can modify the font type and size within Settings or within settings.json. Here's how:

- **In Settings**
  - Press `Ctrl + ,` to open Settings.
  - Search for "terminal font". That should bring you to Features > Terminal (as shown in the figure below). Then you can scroll down for the option you need:
    - Terminal > Integrated: **Font Family**
    - Terminal > Integrated: **Font Size**

![](../assets/ghost/images/2023/11/font.png)

*Figure 4 - Terminal Font Family and Font Size settings*

- **In settings.json**
  - Press F1
  - Search for "user json settings" and click "Preferences: Open User Settings (JSON)".
  - Locate the following:

```json
"terminal.integrated.fontFamily": "Hack",
```

Or, if you want the terminal font to default to the editor font, locate this:

```json
"editor.fontFamily": "'Hack', 'Droid Sans Mono', 'monospace', monospace",
```

Modify these as you will. Consider a [NerdFont](https://www.nerdfonts.com/) for easy reading in the Terminal such as Hack, FiraCode, or Source Code Pro.

## Saving Multiple Terminals

Now it gets tricky. Take a look at the figure below. It shows the list of terminal profiles that I am using in VS Code.

![](../assets/ghost/images/2023/11/list-of-terminals.png)

*Figure 5 - List of Running Terminals*

What if I want to keep re-using these persistently? This is where we can run into some trouble. If you save your workspace and are only running one VS Code window, then these terminals *should* open back up automatically the next time you open the project–"should" being the keyword here. However, if you work in multiple VS Code windows simultaneously (as many of us do), then VS Code can easily get confused and you can lose your additional terminals, especially after closing VS Code, or rebooting the system.

So what to do? First of all, there is no perfect solution (at least that I have found as of yet). But here are some options:

- ⭐ **Use tmux**. This is my #1 solution. That's because it saves its profile *outside* of VS Code. In fact, you could use the profile in any old terminal anywhere on your system. tmux is all you need!  
  To use tmux in this manner, do the following:
  - Start a default terminal (Bash for example).
  - Create a new tmux session: `tmux new -s <session_name>`
  - Configure your splits, windows, shell types for each terminal, and so on.
  - Whenever you re-open VS Code, open a default terminal and access the session: `tmux a -t <session_name>`. Your terminal session should pop up immediately–exactly as you left it. Done.

!!! warning ""

    🗒️ To make the tmux sessions persistent across reboots, use a plugin such as [tmux resurrect](https://github.com/tmux-plugins/tmux-resurrect). Have I mentioned how awesome tmux is lately? 🤩

While tmux is my #1 solution for saving lots of terminals, it doesn't actually solve the problem of saving multiple terminals that use different profiles *in* VS Code.   
Some other options include custom extensions, setting persistent sessions to "true", and using tasks. Let's discuss those a bit further:

- **Use an Extension**:
  - [Terminals Manager](https://marketplace.visualstudio.com/items?itemName=fabiospampinato.vscode-terminals) (my favorite). To use this, install the extension, build a terminals.json file, and run it (`F1` and "Terminals: Run"). If for some reason they are lost the next time a project is opened, simply run the command again, and they are back. You can also select your path and add commands to the JSON file. Very handy! Below you will find an example terminals.json file that runs on one of my Linux systems:

```json
{
  "autorun": false,
  "terminals": [
    {
      "name": "Fish",
      "shellPath": "/bin/fish",
      "icon": "terminal-debian",
      "color": "terminal.ansiRed",
      "focus": true
    },   
    {
      "name": "BASH",
      "shellPath": "/bin/bash",
      "description": "A wonderful yellow Bash terminal",
      "icon": "terminal-bash",
      "color": "terminal.ansiYellow",
      "focus": true,
      "command": "echo \"Hello World\""
    },
    {
      "name": "ZSH",
      "shellPath": "/bin/zsh",
      "icon": "zap",
      "color": "terminal.ansiCyan",
      "focus": true
    },
    {
      "name": "pwsh",
      "shellPath": "/bin/pwsh",
      "icon": "terminal-powershell",
      "color": "terminal.ansiBlue",
      "focus": true
    },
    {
      "name": "tmux",
      "shellPath": "tmux",
      "icon": "terminal-tmux",
      "color": "terminal.ansiMagenta",
      "focus": true
    }    
  ]
}
```

- [Restore Terminals](https://marketplace.visualstudio.com/items?itemName=EthanSK.restore-terminals) — This extension is also good, but as of the writing of this article, Terminals Manager is better maintained.

- **Make sure that terminals are set to save persistently**. This is the default option in VS Code, but who knows, perhaps it was modified in some way. (Careful with this, it could have unexpected results.) Add this to your settings.json:   
  `"terminal.integrated.enablePersistentSessions": true,`
- **Use Tasks**. This can work, but a warning—it requires some doing and if not done right can use a lot of resources on your system:
  - Create a tasks.json file in your project. (Best done in your .vscode directory)
  - Configure it to run the terminals that you want. I'm providing an example below. For more about automating tasks, click [here](https://code.visualstudio.com/docs/terminal/basics#_automating-terminals-with-tasks).

- *Note*: If you do decide to use Tasks, or an extension, you may have to set the previous persistent configuration to "false". Otherwise, you might end up with conflicts or perhaps *lots* of terminals!

```json
{
    "tasks": [
        {
            "type": "shell",
            "label": "BASH!",
            "command": "/bin/bash",
            "args": [
                "-l"
            ],
            "icon": {
                "color": "terminal.ansiBlue",
                "id": "beaker"
            },
            "isBackground": false,
            "presentation": {
                "echo": true,
                "reveal": "always",
                "focus": true,
                "panel": "dedicated",
                "showReuseMessage": true,
                "clear": true
            },
            "problemMatcher": [],
            "group": {
                "kind": "build",
                "isDefault": true
            }
        }
    ]
}
```

Example of using "Tasks" to launch a terminal. Press `Ctrl + Shift + B` to run the task.

Tasks is designed to automatically execute things in the integrated terminal(s). So for example, if you have scripts that need to run, or programs to be tested, Tasks is the way to go. It might not be the best option for simply "opening" blank terminals, but it has potential.

!!! info ""

    🤔 Tasks goes beyond the scope of this article, but perhaps something I will cover in the future.

## Summary

In this deep-dive post, we showed the basics of the VS Code integrated terminal: how to open it, hide it, and terminate it. We demonstrated how to add more terminals beyond the default. Then we showed how to split the terminal as well as maximize it. We also demonstrated how to build new profiles, work with terminal fonts, and how to save multiple terminals.

!!! abstract ""

    🙏 So now you know a little bit more about the integrated terminal in VS Code—I hope! Use it and enjoy it. As I often say: "Where do admins live? In the command line!" The VS Code integrated terminal provides for a very good command line experience.

