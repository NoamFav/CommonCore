/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_strdup.c                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: nfavier <noam.favier@learner.42.tech>      +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/14 14:14:28 by nfavier           #+#    #+#             */
/*   Updated: 2026/11/14 14:14:29 by nfavier          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "libft.h"

char	*ft_strdup(const char *src)
{
	size_t	len;
	char	*cp;

	if (!src)
		return (NULL);
	len = ft_strlen(src);
	cp = malloc((len + 1) * sizeof(char));
	if (!cp)
		return (NULL);
	ft_memcpy(cp, src, len + 1);
	return (cp);
}
