NAME		= libftprintf.a
CC			= cc
CFLAGS		= -Wall -Wextra -Werror
LIBFT_DIR	= ../libft/
INCLUDES	= ft_printf.h $(LIBFT_DIR)/libft.h
AR			= ar rcs
SRCS		= ft_printf.c src/put_base.c src/put_int.c src/put_ptr.c src/put_str.c
OBJS		= $(SRCS:.c=.o)

all: $(NAME)

$(NAME): $(OBJS)
	make -C $(LIBFT_DIR)
	cp $(LIBFT_DIR)/libft.a $(NAME)
	$(AR) $(NAME) $(OBJS)

%.o: %.c $(INCLUDES)
	$(CC) $(CFLAGS) -c $< -o $@

clean:
	make -C $(LIBFT_DIR) clean
	rm -f $(OBJS)

fclean: clean
	make -C $(LIBFT_DIR) fclean
	rm -f $(NAME)

re: fclean all

.PHONY: all clean fclean re
