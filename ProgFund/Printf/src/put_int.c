/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   put_int.c                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: noamfavier <noam.favier@learner.42.tech>   +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/05 22:57:35 by noamfavier        #+#    #+#             */
/*   Updated: 2026/11/06 00:14:37 by noamfavier       ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */
#include "../ft_printf.h"

int	put_int(int n)
{
	long	nb;
	int		sign;
	int		ret;

	nb = n;
	sign = 0;
	if (nb < 0)
	{
		sign = write(1, "-", 1);
		nb = -nb;
	}
	ret = put_base(nb, BASE_10);
	if (sign == -1 || ret == -1)
		return (-1);
	return (ret + sign);
}
