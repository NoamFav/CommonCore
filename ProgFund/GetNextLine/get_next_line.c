/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   get_next_line.c                                    :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: nfavier <noam.favier@learner.42.tech>      +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/11/10 18:12:29 by nfavier           #+#    #+#             */
/*   Updated: 2026/11/10 18:12:29 by nfavier          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "get_next_line.h"

ssize_t	stash_read(int fd, t_stash *stash)
{
	ssize_t	n;

	n = read(fd, stash->data + stash->len, BUFFER_SIZE);
	if (n > 0)
	{
		stash->len += n;
		stash->data[stash->len] = '\0';
	}
	return (n);
}

char	*stash_flush(t_stash *stash, ssize_t n)
{
	char	*line;

	if (n < 0 || stash->len == 0)
		return (free_all(stash));
	line = stash->data;
	*stash = (t_stash){NULL, 0, 0, 0, 0, 0};
	return (line);
}

char	*get_next_line(int fd)
{
	static t_stash	stash;

	if (fd < 0 || BUFFER_SIZE <= 0)
		return (NULL);
	while (1)
	{
		if (!expand_buff(&stash))
			return (NULL);
		stash.index = isin(stash.data + stash.scan, stash.len - stash.scan);
		if (stash.index >= 0)
			return (pop_line(&stash));
		stash.scan = stash.len;
		stash.n = stash_read(fd, &stash);
		if (stash.n <= 0)
			return (stash_flush(&stash, stash.n));
	}
}
