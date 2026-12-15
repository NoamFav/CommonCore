/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_printf.h                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: nfavier </var/spool/mail/nfavier>          +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/04 18:11:48 by nfavier           #+#    #+#             */
/*   Updated: 2026/11/06 00:16:04 by noamfavier       ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */
#ifndef FT_PRINTF_H
# define FT_PRINTF_H

# include "../libft/libft.h"
# include <stdarg.h>
# include <stddef.h>
# include <unistd.h>

# define BASE_10 "0123456789"
# define BASE_16 "0123456789abcdef"
# define BASE_16_UP "0123456789ABCDEF"

int	ft_printf(const char *format, ...);
int	dispatch(char c, va_list *ap);
int	put_int(int n);
int	put_str(char *s);
int	put_base(unsigned long n, char *base);
int	put_ptr(void *p);

#endif
