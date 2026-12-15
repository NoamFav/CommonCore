/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   put_ptr.c                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: noamfavier <noam.favier@learner.42.tech>   +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/06 00:06:19 by noamfavier        #+#    #+#             */
/*   Updated: 2026/11/06 00:14:24 by noamfavier       ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */
#include "../ft_printf.h"

int	put_ptr(void *p)
{
	int	count;
	int	len;

	if (!p)
		return (write(1, "(nil)", 5));
	count = write(1, "0x", 2);
	len = put_base((unsigned long)p, BASE_16);
	if (len == -1 || count == -1)
		return (-1);
	return (len + count);
}
