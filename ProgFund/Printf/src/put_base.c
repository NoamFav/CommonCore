/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   put_base.c                                         :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: noamfavier <noam.favier@learner.42.tech>   +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/05 23:28:19 by noamfavier        #+#    #+#             */
/*   Updated: 2026/11/06 00:14:42 by noamfavier       ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */
#include "../ft_printf.h"

static int	ft_decimal_to_base(char res[], unsigned long n, char *base)
{
	size_t	i;
	size_t	len;
	int		tmp;
	int		base_n;

	i = 0;
	tmp = 42;
	base_n = ft_strlen(base);
	while (n > 0)
	{
		res[i++] = base[n % base_n];
		n /= base_n;
	}
	len = i;
	i = (size_t)-1;
	while (++i < len / 2)
	{
		tmp = res[i];
		res[i] = res[len - i - 1];
		res[len - i - 1] = tmp;
	}
	return (len);
}

int	put_base(unsigned long n, char *base)
{
	char	buf[65];
	int		len;

	if (n == 0)
		return (write(1, "0", 1));
	len = ft_decimal_to_base(buf, n, base);
	return (write(1, buf, len));
}
