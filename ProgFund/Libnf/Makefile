# **************************************************************************** #
#                                    libnf                                     #
# **************************************************************************** #

NAME		:= libnf.a

CC			:= cc
CFLAGS		:= -Wall -Wextra -Werror
CPPFLAGS	:= -Iincludes -MMD -MP
AR			:= ar rcs
RM			:= rm -rf

SRC_DIR		:= src
OBJ_DIR		:= obj

# ---------------------------------------------------------------------------- #
#                                   sources                                    #
# ---------------------------------------------------------------------------- #

FD			:= nf_putchar_fd nf_putendl_fd nf_putnbr_fd nf_putstr_fd

GNL			:= get_next_line get_next_line_utils

LST			:= nf_lstadd_back nf_lstadd_front nf_lstclear nf_lstdelone \
			   nf_lstiter nf_lstlast nf_lstmap nf_lstnew nf_lstsize

MEMORY		:= nf_bzero nf_calloc nf_memchr nf_memcmp nf_memcpy \
			   nf_memmove nf_memset

OTHER		:= nf_atoi nf_itoa nf_tolower nf_toupper

PRINTF		:= nf_printf put_base

STR			:= nf_split nf_strchr nf_strdup nf_striteri nf_strjoin \
			   nf_strlcat nf_strlcpy nf_strlen nf_strmapi nf_strncmp \
			   nf_strnstr nf_strrchr nf_strtrim nf_substr

TYPE		:= nf_isalnum nf_isalpha nf_isascii nf_isdigit nf_isprint

SRCS		:= $(addprefix fd/,		$(FD)) \
			   $(addprefix gnl/,	$(GNL)) \
			   $(addprefix lst/,	$(LST)) \
			   $(addprefix memory/,	$(MEMORY)) \
			   $(addprefix other/,	$(OTHER)) \
			   $(addprefix printf/,	$(PRINTF)) \
			   $(addprefix str/,	$(STR)) \
			   $(addprefix type/,	$(TYPE))

OBJS		:= $(addprefix $(OBJ_DIR)/, $(addsuffix .o, $(SRCS)))
DEPS		:= $(OBJS:.o=.d)

# ---------------------------------------------------------------------------- #
#                         go fast: use every core                              #
# ---------------------------------------------------------------------------- #

NPROC		:= $(shell nproc 2>/dev/null || sysctl -n hw.ncpu 2>/dev/null || echo 4)
MAKEFLAGS	+= -j$(NPROC) --no-print-directory

# ---------------------------------------------------------------------------- #
#                         colors (make V=1 for raw output)                     #
# ---------------------------------------------------------------------------- #

RESET		:= \033[0m
BOLD		:= \033[1m
DIM			:= \033[2m
RED			:= \033[31m
GREEN		:= \033[32m
YELLOW		:= \033[33m
BLUE		:= \033[34m
MAGENTA		:= \033[35m
CYAN		:= \033[36m

ifeq ($(V),1)
  Q			:=
  LOG		:= @true
else
  Q			:= @
  LOG		:= @printf
endif

# ---------------------------------------------------------------------------- #
#                                    rules                                     #
# ---------------------------------------------------------------------------- #

all: $(NAME)

$(NAME): $(OBJS)
	$(Q)$(AR) $@ $^
	$(LOG) "$(BOLD)$(GREEN)✓ linked$(RESET)   $(BOLD)$@$(RESET) $(DIM)($(words $^) objects)$(RESET)\n"

$(OBJ_DIR)/%.o: $(SRC_DIR)/%.c
	@mkdir -p $(@D)
	$(LOG) "$(CYAN)  CC$(RESET)  $(DIM)$(dir $*)$(RESET)$(notdir $*)\n"
	$(Q)$(CC) $(CFLAGS) $(CPPFLAGS) -c $< -o $@

clean:
	$(LOG) "$(YELLOW)✗ removed$(RESET)  $(OBJ_DIR)/\n"
	$(Q)$(RM) $(OBJ_DIR)

fclean: clean
	$(LOG) "$(RED)✗ removed$(RESET)  $(NAME)\n"
	$(Q)$(RM) $(NAME)

# sequential on purpose: `re: fclean all` races under -j
re:
	@$(MAKE) fclean
	@$(MAKE) all

-include $(DEPS)

.PHONY: all clean fclean re
