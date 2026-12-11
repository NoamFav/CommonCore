/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void nf_lstiter(t_list *begin_list, void (*f)(void *)) {
  t_list *current;

  current = begin_list;
  while (current) {
    (*f)(current->content);
    current = current->next;
  }
}
