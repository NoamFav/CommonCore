/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_memcmp.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: nfavier <noam.favier@learner.42.tech>      +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/14 14:14:49 by nfavier           #+#    #+#             */
/*   Updated: 2026/11/14 14:14:49 by nfavier          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

int	ft_memcmp(const void *a, const void *b, size_t n)
{
	const unsigned char	*p = a;
	const unsigned char	*q = b;

	while (n--)
	{
		if (*p != *q)
			return ((int)*p - (int)*q);
		p++;
		q++;
	}
	return (0);
}
