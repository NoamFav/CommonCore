/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

t_list *nf_lstnew(void *content) {
  t_list *head;

  head = malloc(sizeof(t_list));
  if (!head)
    return (NULL);
  head->next = NULL;
  head->content = content;
  return (head);
}
