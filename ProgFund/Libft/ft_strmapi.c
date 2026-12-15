/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_strmapi.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: nfavier <noam.favier@learner.42.tech>      +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/14 14:15:23 by nfavier           #+#    #+#             */
/*   Updated: 2026/11/14 14:15:24 by nfavier          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

char	*ft_strmapi(char const *s, char (*f)(unsigned int, char))
{
	size_t			len;
	unsigned int	i;
	char			*out;

	i = (unsigned int) - 1;
	len = ft_strlen(s);
	out = malloc(len * sizeof(char) + 1);
	if (!out)
		return (NULL);
	while (s[++i])
		out[i] = (*f)(i, s[i]);
	out[i] = '\0';
	return (out);
}
