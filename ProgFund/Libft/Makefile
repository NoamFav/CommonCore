# **************************************************************************** #
#                                    libft                                     #
# **************************************************************************** #

NAME		:= libft.a

CC			:= cc
CFLAGS		:= -Wall -Wextra -Werror
CPPFLAGS	:= -I -MMD -MP
AR			:= ar rcs
RM			:= rm -rf

SRC_DIR		:= .
OBJ_DIR		:= obj

# ---------------------------------------------------------------------------- #
#                                   sources                                    #
# ---------------------------------------------------------------------------- #

FD			:= ft_putchar_fd ft_putendl_fd ft_putnbr_fd ft_putstr_fd

LST			:= ft_lstadd_back ft_lstadd_front ft_lstclear ft_lstdelone \
			   ft_lstiter ft_lstlast ft_lstmap ft_lstnew ft_lstsize

MEMORY		:= ft_bzero ft_calloc ft_memchr ft_memcmp ft_memcpy \
			   ft_memmove ft_memset

OTHER		:= ft_atoi ft_itoa ft_tolower ft_toupper

STR			:= ft_split ft_strchr ft_strdup ft_striteri ft_strjoin \
			   ft_strlcat ft_strlcpy ft_strlen ft_strmapi ft_strncmp \
			   ft_strnstr ft_strrchr ft_strtrim ft_substr

TYPE		:= ft_isalnum ft_isalpha ft_isascii ft_isdigit ft_isprint

SRCS		:= $(FD) $(LST) $(MEMORY) $(OTHER) $(STR) $(TYPE)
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
