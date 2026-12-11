/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

t_list *nf_lstlast(t_list *begin_list) {
  t_list *current;

  current = begin_list;
  if (!current)
    return (NULL);
  while (current->next) {
    current = current->next;
  }
  return (current);
}
