/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line_utils.c                              :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: nfavier <noam.favier@learner.42.tech>      +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/10 18:13:20 by nfavier           #+#    #+#             */
/*   Updated: 2026/11/10 18:13:20 by nfavier          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

char	*free_all(t_stash *stash)
{
	free(stash->data);
	*stash = (t_stash){NULL, 0, 0, 0, 0, 0};
	return (NULL);
}

int	expand_buff(t_stash *stash)
{
	char	*tmp;
	size_t	a;
	size_t	b;

	if (stash->len + BUFFER_SIZE > stash->cap)
	{
		a = stash->cap + stash->cap / 2;
		b = stash->len + BUFFER_SIZE;
		if (a > b)
			stash->cap = a;
		else
			stash->cap = b;
		tmp = gnl_strdup(*stash);
		if (!tmp)
		{
			free_all(stash);
			return (0);
		}
		free(stash->data);
		stash->data = tmp;
	}
	return (1);
}

char	*pop_line(t_stash *stash)
{
	char	*line;
	size_t	i;
	size_t	len;

	len = stash->scan + stash->index + 1;
	line = gnl_strdup((t_stash){stash->data, len, len, 0, 0, 0});
	if (!line)
		return (free_all(stash));
	i = (size_t) - 1;
	while (++i < stash->len - len)
		stash->data[i] = stash->data[i + len];
	stash->len -= len;
	stash->data[stash->len] = '\0';
	stash->scan = 0;
	return (line);
}

char	*gnl_strdup(t_stash stash)
{
	size_t	i;
	char	*cp;

	i = (size_t) - 1;
	if (!stash.data && stash.len > 0)
		return (NULL);
	cp = malloc((stash.cap + 1) * sizeof(char));
	if (!cp)
		return (NULL);
	while (++i < stash.len)
		cp[i] = stash.data[i];
	cp[i] = '\0';
	return (cp);
}

ssize_t	isin(const char *str, size_t len)
{
	size_t	i;

	i = 0;
	while (i < len)
	{
		if (str[i] == '\n')
			return ((ssize_t)i);
		i++;
	}
	return (-1);
}
