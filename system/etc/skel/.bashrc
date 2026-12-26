# Terminal FuryOS
case $- in *i*) ;; *) return;; esac
HISTCONTROL=ignoreboth; HISTSIZE=5000; shopt -s histappend checkwinsize
PS1='\[\e[38;2;155;163;176m\]\w\[\e[0m\] \[\e[38;2;255;106;61m\]\$\[\e[0m\] '
[ -n "$CONTAINER_ID" ] && PS1='\[\e[38;2;255;184;107m\]pentest\[\e[0m\] '$PS1
PS1='\[\e]0;\w\a\]'$PS1
PATH=$PATH:/usr/sbin:/sbin:$HOME/.local/bin
alias ls='ls --color=auto' ll='ls -lh --color=auto' grep='grep --color=auto' ip='ip -color=auto'
[ -r /usr/share/bash-completion/bash_completion ] && . /usr/share/bash-completion/bash_completion
